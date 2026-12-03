// Window helper for playtesting ScummVM on macOS (run with `swift scripts/ngi_window.swift ...`).
//
//   find NAME                      list on-screen windows whose owner name contains NAME:
//                                  `windowID pid x y width height title` (global screen points)
//   shot NAME OUT.png              capture the main (largest) matching window to OUT.png (no desktop, no other apps); the other
//                                  windows of the process (the ImGui debugger opens its windows as separate native windows,
//                                  e.g. the Info window) go to OUT-w1.png, OUT-w2.png, ...
//   hidmove NAME X Y               moves the pointer to X,Y of the window without a click (hover)
//   hidclick NAME X Y              real system-level left click at X,Y in WINDOW coordinates (points, origin at
//                                  the top-left of the window frame, as in `shot` images divided by 2). It only
//                                  fires if the topmost window at that position belongs to NAME, otherwise it
//                                  refuses (exit 3) and says what is on top, so it can never hit another app.
//   hiddragwatch NAME X1 Y1 X2 Y2 N LOGFILE TEXT HOLD_MS  like hiddrag, but the move stops as soon as the line TEXT (a plain substring) is new in LOGFILE (the game logs
//                                  "HIGHLIGHT on" when the item on the cursor is over something it can be used on); prints "holding" when it stops; release after HOLD_MS;
//                                  a further argument "end": move to X2,Y2 first, then wait there for a new TEXT line
//   hiddrag NAME X1 Y1 X2 Y2 [N [HOLD_MS]]  press at X1,Y1, move to X2,Y2 in N steps (default 40), wait HOLD_MS (default 0), release; same safety checks
//
// Needs the Accessibility permission of the host terminal (check: swift scripts/ngi_ax_check.swift). Raise the
// window first (scripts/ngi_quit_game.sh does it with System Events). Events posted to a process (postToPid)
// and NSRunningApplication.activate were tried and have no effect on ScummVM.
import Cocoa
import CoreGraphics

func windows(matching name: String) -> [[String: Any]] {
    let list = CGWindowListCopyWindowInfo([.optionOnScreenOnly, .excludeDesktopElements], kCGNullWindowID) as? [[String: Any]] ?? []
    return list.filter { (($0[kCGWindowOwnerName as String] as? String) ?? "").lowercased().contains(name.lowercased())
        && ($0[kCGWindowLayer as String] as? Int ?? 0) == 0 }
}

func bounds(_ w: [String: Any]) -> CGRect {
    let b = w[kCGWindowBounds as String] as? [String: CGFloat] ?? [:]
    return CGRect(x: b["X"] ?? 0, y: b["Y"] ?? 0, width: b["Width"] ?? 0, height: b["Height"] ?? 0)
}

let args = CommandLine.arguments
guard args.count >= 3 else { print("usage: see the header of this file"); exit(2) }
let cmd = args[1], name = args[2]
var ws = windows(matching: name)
// the main window is the largest one: the windows of the ImGui debugger are separate native windows of the same process
ws.sort { bounds($0).width * bounds($0).height > bounds($1).width * bounds($1).height }

switch cmd {
case "find":
    for w in ws {
        let r = bounds(w)
        print("\(w[kCGWindowNumber as String] ?? 0) pid=\(w[kCGWindowOwnerPID as String] ?? 0) \(Int(r.minX)) \(Int(r.minY)) \(Int(r.width)) \(Int(r.height)) \"\(w[kCGWindowName as String] ?? "")\"")
    }
    if ws.isEmpty { exit(1) }
case "shot":
    guard args.count >= 4, let w = ws.first, let id = w[kCGWindowNumber as String] as? Int else { print("no window"); exit(1) }
    var n = 0
    for window in ws {
        guard let windowId = window[kCGWindowNumber as String] as? Int else { continue }
        let out = n == 0 ? args[3] : args[3].replacingOccurrences(of: ".png", with: "-w\(n).png")
        let p = Process()
        p.executableURL = URL(fileURLWithPath: "/usr/sbin/screencapture")
        p.arguments = ["-x", "-o", "-l", String(windowId), out]
        try p.run(); p.waitUntilExit()
        let r = bounds(window)
        print("window \(windowId) at \(Int(r.minX)),\(Int(r.minY)) size \(Int(r.width))x\(Int(r.height)) points -> \(out)")
        n += 1
    }
    _ = id
case "hidclick":
    guard args.count >= 5, let w = ws.first, let wid = w[kCGWindowNumber as String] as? Int,
          let x = Double(args[3]), let y = Double(args[4]) else { print("no window or bad arguments"); exit(1) }
    let r = bounds(w)
    let pt = CGPoint(x: r.minX + x, y: r.minY + y)
    let all = CGWindowListCopyWindowInfo([.optionOnScreenOnly], kCGNullWindowID) as? [[String: Any]] ?? []
    let top = all.first { ($0[kCGWindowLayer as String] as? Int ?? 0) == 0 && bounds($0).contains(pt) }
    guard let t = top, (t[kCGWindowNumber as String] as? Int) == wid else {
        print("REFUSED: the window on top at (\(pt.x), \(pt.y)) is \"\(top?[kCGWindowOwnerName as String] ?? "none")\", not \(name)")
        exit(3)
    }
    for type in [CGEventType.mouseMoved, .leftMouseDown, .leftMouseUp] {
        guard let e = CGEvent(mouseEventSource: nil, mouseType: type, mouseCursorPosition: pt, mouseButton: .left) else { continue }
        e.post(tap: .cghidEventTap)
        usleep(100_000)
    }
    print("clicked (system level) at screen (\(pt.x), \(pt.y))")
case "hidmove":
    // moves the pointer to X,Y of the window without pressing a button (hover)
    guard args.count >= 5, let w = ws.first, let wid = w[kCGWindowNumber as String] as? Int,
          let x = Double(args[3]), let y = Double(args[4]) else { print("no window or bad arguments"); exit(1) }
    let r = bounds(w)
    let pt = CGPoint(x: r.minX + x, y: r.minY + y)
    let all = CGWindowListCopyWindowInfo([.optionOnScreenOnly], kCGNullWindowID) as? [[String: Any]] ?? []
    let top = all.first { ($0[kCGWindowLayer as String] as? Int ?? 0) == 0 && bounds($0).contains(pt) }
    guard let t = top, (t[kCGWindowNumber as String] as? Int) == wid else {
        print("REFUSED: the window on top at (\(pt.x), \(pt.y)) is \"\(top?[kCGWindowOwnerName as String] ?? "none")\", not \(name)")
        exit(3)
    }
    for _ in 0..<3 {
        guard let e = CGEvent(mouseEventSource: nil, mouseType: .mouseMoved, mouseCursorPosition: pt, mouseButton: .left) else { continue }
        e.post(tap: .cghidEventTap)
        usleep(100_000)
    }
    print("moved (system level) to screen (\(pt.x), \(pt.y))")
case "hiddrag":
    guard args.count >= 7, let w = ws.first, let wid = w[kCGWindowNumber as String] as? Int,
          let x1 = Double(args[3]), let y1 = Double(args[4]), let x2 = Double(args[5]), let y2 = Double(args[6]) else {
        print("no window or bad arguments"); exit(1) }
    let steps = args.count >= 8 ? max(1, Int(args[7]) ?? 40) : 40
    let r = bounds(w)
    let all = CGWindowListCopyWindowInfo([.optionOnScreenOnly], kCGNullWindowID) as? [[String: Any]] ?? []
    for (px, py) in [(x1, y1), (x2, y2)] {
        let p = CGPoint(x: r.minX + px, y: r.minY + py)
        let top = all.first { ($0[kCGWindowLayer as String] as? Int ?? 0) == 0 && bounds($0).contains(p) }
        guard let t = top, (t[kCGWindowNumber as String] as? Int) == wid else {
            print("REFUSED: the window on top at (\(p.x), \(p.y)) is \"\(top?[kCGWindowOwnerName as String] ?? "none")\", not \(name)")
            exit(3)
        }
    }
    func post(_ type: CGEventType, _ x: Double, _ y: Double) {
        let p = CGPoint(x: r.minX + x, y: r.minY + y)
        CGEvent(mouseEventSource: nil, mouseType: type, mouseCursorPosition: p, mouseButton: .left)?.post(tap: .cghidEventTap)
    }
    post(.mouseMoved, x1, y1); usleep(100_000)
    post(.leftMouseDown, x1, y1); usleep(100_000)
    for i in 1...steps {
        let f = Double(i) / Double(steps)
        post(.leftMouseDragged, x1 + (x2 - x1) * f, y1 + (y2 - y1) * f)
        usleep(15_000)
    }
    if args.count >= 9, let hold = Int(args[8]), hold > 0 { usleep(UInt32(hold) * 1000) }
    post(.leftMouseUp, x2, y2)
    print("dragged (system level) in window from (\(x1), \(y1)) to (\(x2), \(y2))")
case "hiddragwatch":
    guard args.count >= 11, let w = ws.first, let wid = w[kCGWindowNumber as String] as? Int,
          let x1 = Double(args[3]), let y1 = Double(args[4]), let x2 = Double(args[5]), let y2 = Double(args[6]), let steps = Int(args[7]), let hold = Int(args[10]) else {
        print("no window or bad arguments"); exit(1) }
    let logPath = args[8]
    let text = args[9]
    // a last argument "end": go to the end of the path first, then wait for a new TEXT line (a target with thin parts)
    let atEnd = args.count >= 12 && args[11] == "end"
    func logSize() -> Int { return (try? FileManager.default.attributesOfItem(atPath: logPath)[.size] as? Int) ?? 0 }
    var startSize = logSize()
    func matched() -> Bool {
        guard let h = FileHandle(forReadingAtPath: logPath) else { return false }
        defer { try? h.close() }
        h.seek(toFileOffset: UInt64(startSize))
        let data = h.readDataToEndOfFile()
        return String(decoding: data, as: UTF8.self).contains(text)
    }
    let r = bounds(w)
    let all = CGWindowListCopyWindowInfo([.optionOnScreenOnly], kCGNullWindowID) as? [[String: Any]] ?? []
    for (px, py) in [(x1, y1), (x2, y2)] {
        let p = CGPoint(x: r.minX + px, y: r.minY + py)
        let top = all.first { ($0[kCGWindowLayer as String] as? Int ?? 0) == 0 && bounds($0).contains(p) }
        guard let t = top, (t[kCGWindowNumber as String] as? Int) == wid else {
            print("REFUSED: the window on top at (\(p.x), \(p.y)) is \"\(top?[kCGWindowOwnerName as String] ?? "none")\", not \(name)")
            exit(3)
        }
    }
    func post(_ type: CGEventType, _ x: Double, _ y: Double) {
        let p = CGPoint(x: r.minX + x, y: r.minY + y)
        CGEvent(mouseEventSource: nil, mouseType: type, mouseCursorPosition: p, mouseButton: .left)?.post(tap: .cghidEventTap)
    }
    post(.mouseMoved, x1, y1); usleep(100_000)
    post(.leftMouseDown, x1, y1); usleep(100_000)
    var lastX = x1, lastY = y1
    var found = false
    for i in 1...steps {
        let f = Double(i) / Double(steps)
        lastX = x1 + (x2 - x1) * f; lastY = y1 + (y2 - y1) * f
        post(.leftMouseDragged, lastX, lastY)
        usleep(60_000)
        if !atEnd && matched() { found = true; break }
    }
    if atEnd { startSize = logSize() }
    // the end of the path is reached without the text: wait there (Dude may still be busy), up to 15 s, the item stays pressed
    var waited = 0
    while !found && waited < 150 {
        usleep(100_000); waited += 1
        if matched() { found = true }
    }
    print("holding at (\(lastX), \(lastY)) matched \(found)")
    fflush(stdout)
    if hold > 0 { usleep(UInt32(hold) * 1000) }
    post(.leftMouseUp, lastX, lastY)
    print("dragged (system level) in window from (\(x1), \(y1)) to (\(lastX), \(lastY)), watched for \(text): \(found)")
default:
    print("unknown command"); exit(2)
}
