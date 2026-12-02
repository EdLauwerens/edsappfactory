// Snijdt uit een menubalk-label (bovenste helft lichte balk, onderste helft donkere balk) de donkere onderste helft.
// Gebruik: swift design/crop_menubar.swift <invoer.png> <uitvoer.png>
import AppKit
let a = CommandLine.arguments
let src = NSBitmapImageRep(data: try! Data(contentsOf: URL(fileURLWithPath: a[1])))!
let w = src.pixelsWide, h = src.pixelsHigh, half = h / 2
let cg = src.cgImage!.cropping(to: CGRect(x: 0, y: h - half, width: w, height: half))!  // CGImage: y vanaf boven
let out = NSBitmapImageRep(cgImage: cg)
try! out.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: a[2]))
print(a[2], w, "x", half)
