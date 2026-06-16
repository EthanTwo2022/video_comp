#!/usr/bin/env python3
"""Compress and convert video files to MP4 using ffmpeg (H.264 + AAC)."""

import argparse
import os
import subprocess
import sys
from pathlib import Path


DEFAULT_OUTPUT_DIR = os.path.expanduser("~/Videos/compressedmp4")
DEFAULT_CRF = 23
DEFAULT_PRESET = "medium"


def compress_video(
    input_path: str,
    output_dir: str = DEFAULT_OUTPUT_DIR,
    crf: int = DEFAULT_CRF,
    preset: str = DEFAULT_PRESET,
    ss: str = None,
    to: str = None,
) -> str:
    """Compress a video file to MP4 format.

    Args:
        input_path: Path to the input video file.
        output_dir: Directory to save the compressed MP4.
        crf: Constant Rate Factor (0-51, lower = better quality, bigger file).
        preset: Encoding speed preset (ultrafast, superfast, veryfast, faster,
                fast, medium, slow, slower, veryslow).

    Returns:
        Path to the output MP4 file.
    """
    input_path = os.path.abspath(input_path)
    if not os.path.isfile(input_path):
        print(f"Error: Input file not found: {input_path}", file=sys.stderr)
        sys.exit(1)

    os.makedirs(output_dir, exist_ok=True)

    stem = Path(input_path).stem
    output_path = os.path.join(output_dir, f"{stem}.mp4")

    cmd = [
        "ffmpeg",
        "-y",
    ]
    if ss is not None:
        cmd += ["-ss", str(ss)]
    if to is not None:
        cmd += ["-to", str(to)]
    cmd += ["-i", input_path,
        "-vf", "scale=trunc(iw/2)*2:trunc(ih/2)*2",
        "-c:v", "libx264",
        "-crf", str(crf),
        "-preset", preset,
        "-c:a", "aac",
        "-b:a", "128k",
        "-movflags", "+faststart",
        output_path,
    ]

    print(f"Compressing: {input_path}")
    print(f"Output:      {output_path}")
    print(f"CRF: {crf}  Preset: {preset}")
    print("-" * 60)

    result = subprocess.run(cmd, capture_output=False)
    if result.returncode != 0:
        print(f"Error: ffmpeg exited with code {result.returncode}", file=sys.stderr)
        sys.exit(result.returncode)

    input_size = os.path.getsize(input_path)
    output_size = os.path.getsize(output_path)
    ratio = (1 - output_size / input_size) * 100

    print("-" * 60)
    print(f"Input size:  {input_size / 1024 / 1024:.1f} MB")
    print(f"Output size: {output_size / 1024 / 1024:.1f} MB")
    print(f"Compressed:  {ratio:.1f}%")
    print(f"Saved to:    {output_path}")

    return output_path


def main():
    parser = argparse.ArgumentParser(description="Compress video to MP4 (H.264)")
    parser.add_argument("input", nargs="+", help="Input video file(s)")
    parser.add_argument(
        "-o", "--output-dir", default=DEFAULT_OUTPUT_DIR,
        help=f"Output directory (default: {DEFAULT_OUTPUT_DIR})",
    )
    parser.add_argument(
        "--crf", type=int, default=DEFAULT_CRF,
        help=f"CRF value 0-51, lower=better quality (default: {DEFAULT_CRF})",
    )
    parser.add_argument(
        "--preset", default=DEFAULT_PRESET,
        choices=[
            "ultrafast", "superfast", "veryfast", "faster",
            "fast", "medium", "slow", "slower", "veryslow",
        ],
        help=f"Encoding preset (default: {DEFAULT_PRESET})",
    )
    parser.add_argument(
        "-ss", default=None,
        help="Start time (e.g. 10, 0:10, 00:00:10)",
    )
    parser.add_argument(
        "-to", default=None,
        help="End time (e.g. 20, 0:20, 00:00:20)",
    )
    args = parser.parse_args()

    for input_file in args.input:
        compress_video(input_file, args.output_dir, args.crf, args.preset, args.ss, args.to)


if __name__ == "__main__":
    main()
