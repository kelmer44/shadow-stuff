// Repair x86 real-mode switch tables of the form  JMP word ptr CS:[BX + table]  (Turbo C "switch").
//
// Problem (found 24 Nov 2026): Ghidra resolves the CS: table in the wrong segment, reads code bytes as table
// entries and follows them into ~25 other segments. Two functions are wrecked by it (112a:38f4, the printf
// engine 26e0:0087); the real tables are small and their targets lie inside the function's own segment.
//
// What it does:
//   Phase 1 (read-only): finds every such JMP, derives the case count from the preceding  CMP reg,imm  (count = imm+1),
//           reads the real table, and compares it with the computed-jump references Ghidra has now.
//   Phase 2 (asks first): for each MISMATCH it removes the function, clears the garbage code it had absorbed outside
//           its own block, replaces the references with the real ones, marks the table as 16-bit words, disassembles
//           the targets and re-creates the function.
// Run from Script Manager (directory .../shadow-stuff/re/ghidra). After it, tell Claude to re-export (tools/export_ghidra.py).
// @category Shadow
import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.address.AddressRange;
import ghidra.program.model.address.AddressSet;
import ghidra.program.model.address.AddressSetView;
import ghidra.program.model.address.SegmentedAddress;
import ghidra.program.model.address.SegmentedAddressSpace;
import ghidra.program.model.data.ArrayDataType;
import ghidra.program.model.data.WordDataType;
import ghidra.program.model.lang.OperandType;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.Instruction;
import ghidra.program.model.listing.InstructionIterator;
import ghidra.program.model.listing.Listing;
import ghidra.program.model.mem.Memory;
import ghidra.program.model.mem.MemoryBlock;
import ghidra.program.model.scalar.Scalar;
import ghidra.program.model.symbol.RefType;
import ghidra.program.model.symbol.Reference;
import ghidra.program.model.symbol.ReferenceManager;
import ghidra.program.model.symbol.SourceType;
import java.util.ArrayList;
import java.util.List;
import java.util.TreeSet;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

public class FixRealModeSwitches extends GhidraScript {
    private static final Pattern JMP = Pattern.compile("JMP\\s+word ptr CS:\\[BX \\+ 0x([0-9a-fA-F]+)\\]");

    private static class Site {
        Instruction jmp;
        int count;               // number of cases, -1 if no bound found
        Address table;
        List<Address> targets = new ArrayList<>();   // one per case
        TreeSet<Long> expected = new TreeSet<>();    // flat offsets of unique targets
        TreeSet<Long> current = new TreeSet<>();     // flat offsets of current computed-jump refs
        Function func;
        boolean escapes;         // function body leaves the memory block of its entry
        String status;
    }

    @Override
    public void run() throws Exception {
        Listing listing = currentProgram.getListing();
        ReferenceManager rm = currentProgram.getReferenceManager();
        Memory mem = currentProgram.getMemory();
        List<Site> sites = new ArrayList<>();

        InstructionIterator it = listing.getInstructions(true);
        while (it.hasNext()) {
            Instruction in = it.next();
            if (!in.getMnemonicString().equals("JMP")) continue;
            Matcher m = JMP.matcher(in.toString());
            if (!m.find()) continue;
            if (!(in.getAddress() instanceof SegmentedAddress)) continue;
            Site s = new Site();
            s.jmp = in;
            SegmentedAddress ja = (SegmentedAddress) in.getAddress();
            SegmentedAddressSpace sp = (SegmentedAddressSpace) ja.getAddressSpace();
            int seg = ja.getSegment();
            int disp = Integer.parseInt(m.group(1), 16) & 0xffff;
            s.table = sp.getAddress(seg, disp);
            // bound: look back up to 10 instructions for  CMP reg, imm
            s.count = -1;
            Instruction p = in.getPrevious();
            for (int i = 0; i < 10 && p != null; i++, p = p.getPrevious()) {
                if (p.getMnemonicString().equals("CMP") && p.getNumOperands() == 2) {
                    Scalar sc = p.getScalar(1);
                    if (sc != null) { s.count = (int) (sc.getUnsignedValue() + 1); break; }
                }
            }
            s.func = listing.getFunctionContaining(ja);
            MemoryBlock blk = mem.getBlock(ja);
            if (s.func != null && blk != null) {
                AddressSet blockSet = new AddressSet(blk.getStart(), blk.getEnd());
                // the function's real code is the part inside its entry's block
                MemoryBlock eb = mem.getBlock(s.func.getEntryPoint());
                AddressSet entryBlock = new AddressSet(eb.getStart(), eb.getEnd());
                s.escapes = !entryBlock.contains(s.func.getBody());
            }
            if (s.count > 0 && s.count <= 256 && blk != null) {
                boolean ok = true;
                for (int i = 0; i < s.count && ok; i++) {
                    Address ea = sp.getAddress(seg, (disp + 2 * i) & 0xffff);
                    if (!blk.contains(ea)) { ok = false; break; }
                    int off = mem.getShort(ea) & 0xffff;
                    Address t = sp.getAddress(seg, off);
                    if (!blk.contains(t)) { ok = false; break; }
                    s.targets.add(t);
                    s.expected.add(t.getOffset());
                }
                if (!ok) { s.targets.clear(); s.expected.clear(); s.status = "UNKNOWN (table or target outside block)"; }
            } else if (s.status == null) {
                s.status = "UNKNOWN (no CMP bound)";
            }
            for (Reference r : rm.getReferencesFrom(ja))
                if (r.getReferenceType().isJump()) s.current.add(r.getToAddress().getOffset());
            if (s.status == null) s.status = s.expected.equals(s.current) ? "OK" : "MISMATCH";
            sites.add(s);
        }

        // ---- report
        println("==== switch sites: " + sites.size());
        int ok = 0, bad = 0, unk = 0;
        for (Site s : sites) {
            println(String.format("%s  cases=%d table=%s  refs now=%d expected=%d  %s%s  func=%s",
                s.jmp.getAddress(), s.count, s.table, s.current.size(), s.expected.size(), s.status,
                s.escapes ? "  [FUNCTION BODY ESCAPES ITS BLOCK]" : "",
                s.func == null ? "none" : s.func.getEntryPoint().toString()));
            if (s.status.equals("OK")) ok++; else if (s.status.equals("MISMATCH")) bad++; else unk++;
        }
        println("OK " + ok + "   MISMATCH " + bad + "   UNKNOWN " + unk);
        if (bad == 0) { println("Nothing to repair."); return; }
        if (!askYesNo("Repair switches", "Repair the " + bad + " MISMATCH site(s) listed in the console?\n"
            + "(removes and re-creates their functions, clears garbage code outside their own block)")) {
            println("Cancelled; nothing changed.");
            return;
        }

        // ---- repair
        for (Site s : sites) {
            if (!s.status.equals("MISMATCH")) continue;
            Address jmpAddr = s.jmp.getAddress();
            println("-- repairing " + jmpAddr);
            Address entry = null;
            AddressSet garbage = new AddressSet();
            if (s.func != null) {
                entry = s.func.getEntryPoint();
                MemoryBlock eb = mem.getBlock(entry);
                AddressSet entryBlock = new AddressSet(eb.getStart(), eb.getEnd());
                AddressSetView body = s.func.getBody();
                garbage = new AddressSet(body.subtract(entryBlock));
                println("   removing function " + s.func.getName() + " (body " + body.getMinAddress() + " - "
                    + body.getMaxAddress() + "), clearing " + garbage.getNumAddresses() + " bytes outside its block");
                removeFunction(s.func);
            }
            if (!garbage.isEmpty())
                clearListing(garbage);   // nothing of ours (names, comments) exists there yet
            for (Reference r : rm.getReferencesFrom(jmpAddr))
                if (r.getReferenceType().isJump()) rm.delete(r);
            // table as words
            Address tEnd = s.table.add(2L * s.count - 1);
            clearListing(new AddressSet(s.table, tEnd));
            createData(s.table, new ArrayDataType(WordDataType.dataType, s.count, 2));
            // real references and code
            TreeSet<Long> done = new TreeSet<>();
            for (Address t : s.targets) {
                if (!done.add(t.getOffset())) continue;
                rm.addMemoryReference(jmpAddr, t, RefType.COMPUTED_JUMP, SourceType.USER_DEFINED, 0);
                disassemble(t);
            }
            if (entry != null) {
                Function nf = createFunction(entry, null);
                println("   re-created " + (nf == null ? "FAILED" : nf.getName() + " body " + nf.getBody().getMinAddress()
                    + " - " + nf.getBody().getMaxAddress()));
            }
        }
        println("Done. Save the program (Ctrl+S), then ask Claude to re-export and rebuild the ledger.");
    }
}
