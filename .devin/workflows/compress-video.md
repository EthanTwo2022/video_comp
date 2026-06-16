---
description: Compress and convert video files to MP4 using the videocomp conda environment
---

# Compress Video Workflow

Use this workflow to compress video files (e.g. `.webm`, `.mkv`, `.avi`) to H.264 MP4 format. Output files are saved to `~/Videos/compressedmp4/`.

## Steps

1. Activate the `videocomp` conda environment and run the compression script:

// turbo
```bash
conda run -n videocomp python /home/ethan/code/github/videocomp/compress_video.py "<input_video_path>"
```

Replace `<input_video_path>` with the full path to the video file to compress.

2. To compress multiple files at once:

// turbo
```bash
conda run -n videocomp python /home/ethan/code/github/videocomp/compress_video.py "<file1>" "<file2>" ...
```

3. Optional flags:
   - `--crf <value>`: Quality (0-51, default 23, lower = better quality)
   - `--preset <preset>`: Speed (ultrafast/fast/medium/slow/veryslow, default medium)
   - `-o <dir>`: Custom output directory (default `~/Videos/compressedmp4/`)

Example with custom quality:
```bash
conda run -n videocomp python /home/ethan/code/github/videocomp/compress_video.py --crf 28 --preset fast "<input_video_path>"
```
