// Cut clip1.mp4 ... clipN.mp4 into a JPEG sequence for the scroll page. macOS only; needs no ffmpeg.
//
//   swift extract_frames.swift <film dir> <clips> [fps=24] [quality=0.78]
//
// Writes <film dir>/f/c<clip>_<frame>.jpg and prints the frame count of each clip.
// The page needs the same count for every clip: put that number in CONFIG.film.perClip.
import AVFoundation
import CoreGraphics
import Foundation
import ImageIO
import UniformTypeIdentifiers

let args = CommandLine.arguments
guard args.count >= 3, let clips = Int(args[2]) else {
    FileHandle.standardError.write("usage: swift extract_frames.swift <film dir> <clips> [fps] [quality]\n".data(using: .utf8)!)
    exit(2)
}
let dir = args[1]
let fps = args.count > 3 ? Double(args[3]) ?? 24.0 : 24.0
let quality = args.count > 4 ? Double(args[4]) ?? 0.78 : 0.78

try FileManager.default.createDirectory(atPath: "\(dir)/f", withIntermediateDirectories: true)
var counts: [Int] = []
for n in 1...clips {
    let path = "\(dir)/clip\(n).mp4"
    guard FileManager.default.fileExists(atPath: path) else {
        FileHandle.standardError.write("missing \(path)\n".data(using: .utf8)!)
        exit(1)
    }
    let asset = AVURLAsset(url: URL(fileURLWithPath: path))
    let dur = CMTimeGetSeconds(asset.duration)
    let gen = AVAssetImageGenerator(asset: asset)
    gen.requestedTimeToleranceBefore = .zero
    gen.requestedTimeToleranceAfter = .zero
    gen.appliesPreferredTrackTransform = true
    let count = Int((dur * fps).rounded())
    var written = 0
    for i in 0..<count {
        let t = CMTime(seconds: min(Double(i) / fps, dur - 0.001), preferredTimescale: 600)
        guard let img = try? gen.copyCGImage(at: t, actualTime: nil) else { continue }
        let out = URL(fileURLWithPath: String(format: "%@/f/c%d_%03d.jpg", dir, n, written))
        guard let dst = CGImageDestinationCreateWithURL(out as CFURL, UTType.jpeg.identifier as CFString, 1, nil) else { continue }
        CGImageDestinationAddImage(dst, img, [kCGImageDestinationLossyCompressionQuality: quality] as CFDictionary)
        CGImageDestinationFinalize(dst)
        written += 1
    }
    counts.append(written)
    print("clip\(n) duration \(dur) frames \(written)")
}
if Set(counts).count > 1 {
    print("WARNING: frame counts differ \(counts). Use the smallest as perClip, or extract again.")
} else {
    print("perClip \(counts[0])")
}
