// Snijdt de lege rand (en schaduw) van Mac-app-iconen weg, zodat ze even groot ogen als iPhone-iconen.
// Gebruik: swift design/crop_mac_icons.swift <invoer-1024.png> <uitvoer.png>
import AppKit

let args = CommandLine.arguments
let src = NSBitmapImageRep(data: try! Data(contentsOf: URL(fileURLWithPath: args[1])))!
let w = src.pixelsWide, h = src.pixelsHigh
var minX = w, minY = h, maxX = 0, maxY = 0
for y in 0..<h { for x in 0..<w {
    if let c = src.colorAt(x: x, y: y), c.alphaComponent > 0.9 {
        minX = min(minX, x); maxX = max(maxX, x); minY = min(minY, y); maxY = max(maxY, y)
    }
}}
let side = max(maxX - minX, maxY - minY) + 1
let cx = (minX + maxX) / 2, cy = (minY + maxY) / 2
let crop = NSRect(x: cx - side / 2, y: h - (cy + side / 2) - 1, width: side, height: side)  // AppKit: y vanaf onder
print("inhoud: \(side) px van \(w), midden \(cx),\(cy)")
let out = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: 256, pixelsHigh: 256, bitsPerSample: 8, samplesPerPixel: 4,
                           hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!
NSGraphicsContext.saveGraphicsState()
NSGraphicsContext.current = NSGraphicsContext(bitmapImageRep: out)
NSGraphicsContext.current?.imageInterpolation = .high
let img = NSImage(size: NSSize(width: w, height: h)); img.addRepresentation(src)
img.draw(in: NSRect(x: 0, y: 0, width: 256, height: 256), from: crop, operation: .copy, fraction: 1)
NSGraphicsContext.restoreGraphicsState()
try! out.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: args[2]))
