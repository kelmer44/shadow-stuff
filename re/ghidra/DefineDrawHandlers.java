// Define the shape-handler functions of the vector renderer (and the polygon / type-10 bitmap routines they call) that Ghidra never found.
//
// Why: 207c:0483 and its three siblings draw each command of a sprite element by `CALL word ptr CS:[BX + 0x15]`, a call table of
// near offsets at 207c:0015. Ghidra cannot follow that, so the handlers (207c:0740 to 207c:08ff) were never created as functions.
// Their roles were read from a Capstone disassembly of the file (see re/contracts/207c_drawing.md).
//
// What it does: marks the table as 11 words, disassembles each handler, creates the function and names it. Safe to run twice.
// Run from Script Manager (directory .../shadow-stuff/re/ghidra). Then save the program and ask Claude to re-export.
// @category Shadow
import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.address.SegmentedAddressSpace;
import ghidra.program.model.data.ArrayDataType;
import ghidra.program.model.data.WordDataType;
import ghidra.program.model.listing.Function;
import ghidra.program.model.symbol.SourceType;

public class DefineDrawHandlers extends GhidraScript {
    private static final String[][] HANDLERS = {
        {"0740", "inferred_draw_cmd_polygon", "type 4: filled polygon (clip, optional outline)"},
        {"0780", "inferred_draw_cmd_rect", "type 5: rectangle, normalised corners, fill and optional outline"},
        {"07c4", "inferred_draw_cmd_polyline", "types 6, 8, 9: one line per point pair"},
        {"07ef", "inferred_draw_cmd_pixels", "type 7: one pixel per point"},
        {"0819", "confirmed_draw_cmd_subelement", "type 0: draw another element by recursion; passes the flip flags down (param2 | CS:[12]) and restores the patch state after; flips verified in Unicorn"},
        {"0856", "confirmed_draw_cmd_bitmap", "type 1: bitmap blit at the first point; flip flags: index ^= flags<<8, mirror X: x -= width (2516:000e), mirror Y: y += height (2516:0056); verified in Unicorn"},
        {"08b4", "inferred_draw_cmd_bitmap2", "type 10: bitmap drawn through another routine (210c:0678)"},
        {"08f2", "inferred_draw_cmd_skip256", "types 2 and 3: no drawing, skips to the end of a 256-point block"},
    };
    // routines in other segments that the handlers call but Ghidra never found: {segment, offset, name, comment}
    private static final String[][] OTHERS = {
        {"1fc3", "000a", "confirmed_poly_fill", "polygon: clip (4 Sutherland-Hodgman passes), edge tables, scanline fill; verified in Unicorn"},
        {"2516", "000e", "confirmed_bitmap_width_pixels", "(index, far section) -> width of the run-coded bitmap record in pixels (16 * first record byte); used for the X flip of type-1 commands"},
        {"210c", "0678", "confirmed_blit_bitmap_type10", "type 10 bitmaps: delta-coded scanline groups, 128-entry fragment table at 210c:0578; verified in Unicorn"},
    };

    // the 26 code fragments of the type-10 decoder (13 families, draw copy and skip copy); reached only through the call table at 210c:0578
    private static final int[] FRAGMENTS = {0x74E, 0x7C0, 0x832, 0x8AE, 0x92A, 0x979, 0x9C8, 0xA1D, 0xA53, 0xA89, 0xAD0, 0xB17, 0xB66,
                                            0xB7C, 0xBEE, 0xC60, 0xCDC, 0xD58, 0xDA7, 0xDF6, 0xE4B, 0xE81, 0xEB7, 0xEFE, 0xF45, 0xF94};

    @Override
    public void run() throws Exception {
        SegmentedAddressSpace sp = (SegmentedAddressSpace) currentProgram.getAddressFactory().getDefaultAddressSpace();
        Address table = sp.getAddress(0x207c, 0x0015);
        clearListing(table, table.add(21));
        createData(table, new ArrayDataType(WordDataType.dataType, 11, 2));
        createLabel(table, "draw_cmd_table", true);
        for (String[] h : HANDLERS) {
            Address a = sp.getAddress(0x207c, Integer.parseInt(h[0], 16));
            disassemble(a);
            Function f = getFunctionAt(a);
            if (f == null) f = createFunction(a, h[1]);
            if (f == null) { println("FAILED to create a function at " + a); continue; }
            f.setName(h[1], SourceType.USER_DEFINED);
            setPlateComment(a, h[2]);
            println(a + "  " + h[1] + "  body " + f.getBody().getMinAddress() + " - " + f.getBody().getMaxAddress());
        }
        for (String[] o : OTHERS) {
            Address a = sp.getAddress(Integer.parseInt(o[0], 16), Integer.parseInt(o[1], 16));
            disassemble(a);
            Function f = getFunctionAt(a);
            if (f == null) f = createFunction(a, o[2]);
            if (f == null) { println("FAILED to create a function at " + a); continue; }
            f.setName(o[2], SourceType.USER_DEFINED);
            setPlateComment(a, o[3]);
            println(a + "  " + o[2] + "  body " + f.getBody().getMinAddress() + " - " + f.getBody().getMaxAddress());
        }
        Address t10 = sp.getAddress(0x210c, 0x0578);
        clearListing(t10, t10.add(255));
        createData(t10, new ArrayDataType(WordDataType.dataType, 128, 2));
        createLabel(t10, "type10_fragment_table", true);
        for (int i = 0; i < FRAGMENTS.length; i++) {
            Address a = sp.getAddress(0x210c, FRAGMENTS[i]);
            disassemble(a);
            Function f = getFunctionAt(a);
            String name = String.format("inferred_type10_fragment_%02d_%s", i % 13, i < 13 ? "draw" : "skip");
            if (f == null) f = createFunction(a, name);
            if (f == null) { println("FAILED to create a function at " + a); continue; }
            f.setName(name, SourceType.USER_DEFINED);
        }
        println("Done. Save the program (Ctrl+S).");
    }
}
