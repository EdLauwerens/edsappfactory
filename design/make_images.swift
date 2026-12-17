// Maakt favicon (PNG 32 en 180) en het deelplaatje (og.png, 1200 x 630) voor Ed's appFactory.
// Gebruik: swift design/make_images.swift   (vanuit de projectmap)
import AppKit
import CoreText

CTFontManagerRegisterFontsForURL(URL(fileURLWithPath: "design/SchibstedGrotesk.ttf") as CFURL, .process, nil)

let pine = NSColor(srgbRed: 0x2E/255, green: 0x4A/255, blue: 0x3E/255, alpha: 1)
let fjord = NSColor(srgbRed: 0xF2/255, green: 0xF4/255, blue: 0xF3/255, alpha: 1)
let ink = NSColor(srgbRed: 0x1C/255, green: 0x23/255, blue: 0x29/255, alpha: 1)
let slate = NSColor(srgbRed: 0x56/255, green: 0x62/255, blue: 0x6C/255, alpha: 1)

func save(_ size: NSSize, _ path: String, _ draw: (NSRect) -> Void) {
    let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: Int(size.width), pixelsHigh: Int(size.height),
                               bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true, isPlanar: false,
                               colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!
    NSGraphicsContext.saveGraphicsState()
    NSGraphicsContext.current = NSGraphicsContext(bitmapImageRep: rep)
    draw(NSRect(origin: .zero, size: size))
    NSGraphicsContext.restoreGraphicsState()
    try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: path))
    print("✓", path)
}

// Favicon: dennengroen vlak met drie witte app-tegels op een rij.
func mark(_ r: NSRect, rounded: Bool) {
    pine.setFill()
    NSBezierPath(roundedRect: r, xRadius: rounded ? r.width * 0.22 : 0, yRadius: rounded ? r.width * 0.22 : 0).fill()
    NSColor.white.setFill()
    let s = r.width * 0.2, gap = r.width * 0.07, total = 3 * s + 2 * gap
    for i in 0..<3 {
        let x = r.minX + (r.width - total) / 2 + CGFloat(i) * (s + gap)
        let y = r.minY + (r.height - s) / 2 - (i == 1 ? 0 : 0)
        NSBezierPath(roundedRect: NSRect(x: x, y: y, width: s, height: s), xRadius: s * 0.24, yRadius: s * 0.24).fill()
    }
}
save(NSSize(width: 32, height: 32), "assets/favicon-32.png") { mark($0, rounded: true) }
save(NSSize(width: 180, height: 180), "assets/apple-touch-icon.png") { mark($0, rounded: false) }

// Deelplaatje: naam, slogan in drie talen en de iconen.
save(NSSize(width: 1200, height: 630), "assets/og.png") { r in
    fjord.setFill(); r.fill()
    func font(_ size: CGFloat, _ weight: NSFont.Weight) -> NSFont {
        let d = NSFontDescriptor(fontAttributes: [.family: "Schibsted Grotesk", .traits: [NSFontDescriptor.TraitKey.weight: weight]])
        return NSFont(descriptor: d, size: size)!
    }
    let title = NSMutableAttributedString(string: "Ed's ", attributes: [.font: font(64, .bold), .foregroundColor: ink, .kern: -2])
    title.append(NSAttributedString(string: "appFactory", attributes: [.font: font(64, .regular), .foregroundColor: ink, .kern: -2]))
    title.draw(at: NSPoint(x: 80, y: 470))
    NSAttributedString(string: "Van idee tot app · From idea to app · Von der Idee zur App",
                       attributes: [.font: font(28, .regular), .foregroundColor: slate]).draw(at: NSPoint(x: 82, y: 410))
    let icons = ["siporsave", "leeflang", "laengerleben", "maxi", "stroomprijs"]
    for (i, name) in icons.enumerated() {
        guard let img = NSImage(contentsOfFile: "assets/icons/\(name).png") else { continue }
        let rect = NSRect(x: 80 + CGFloat(i) * 176, y: 110, width: 150, height: 150)
        NSGraphicsContext.saveGraphicsState()
        NSBezierPath(roundedRect: rect, xRadius: 34, yRadius: 34).addClip()
        img.draw(in: rect)
        NSGraphicsContext.restoreGraphicsState()
    }
}
