<div align="center">

# VideoComp

**One-command video compression for paper submissions**

Compress screen recordings, simulation captures, and experiment videos to H.264 MP4 — so they fit within conference supplementary material size limits.

[![Python 3.6+](https://img.shields.io/badge/Python-≥3.6-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FFmpeg](https://img.shields.io/badge/FFmpeg-required-007808?logo=ffmpeg&logoColor=white)](https://ffmpeg.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

</div>

---

## Why?

Many conferences and journals (ICRA, RSS, CoRL, RA-L, etc.) impose strict file-size limits on supplementary videos. Raw screen recordings or simulation captures are often 10–100× too large. **VideoComp** turns a multi-step FFmpeg pipeline into a single command:

```bash
python compress_video.py "my_experiment.webm"
# → ~/Videos/compressedmp4/my_experiment.mp4  (typically 5-20× smaller)
```

> **Zero pip dependencies** — only Python standard library + system FFmpeg.

---

## Installation

<details>
<summary><b>Option A — conda (recommended)</b></summary>

Installs both Python and FFmpeg in one isolated environment:

```bash
conda create -n videocomp python=3 ffmpeg -y
conda activate videocomp
```

</details>

<details open>
<summary><b>Option B — system FFmpeg</b></summary>

```bash
# Ubuntu / Debian
sudo apt install ffmpeg

# macOS
brew install ffmpeg

# Windows (winget)
winget install FFmpeg
```

Then use any Python ≥ 3.6 you already have.

</details>

---

## Usage

### Basic

```bash
# Single file
python compress_video.py "video.webm"

# Multiple files
python compress_video.py "video1.webm" "video2.mkv" "video3.avi"

# Custom output directory
python compress_video.py -o ./compressed "video.webm"
```

### Tuning Quality (CRF)

CRF controls the quality–size trade-off (0–51, **lower = better quality**). Default: `23`.

```bash
python compress_video.py --crf 18 "video.webm"   # high quality, larger file
python compress_video.py --crf 28 "video.webm"   # smaller file, still decent
```

| CRF | Quality | Typical Use |
|:---:|---------|-------------|
| 18 | Near-lossless | High-quality demos, archival |
| **23** | **Good (default)** | **General screen recordings** |
| 28 | Medium | Most conference submissions |
| 35+ | Low | Quick preview only |

### Tuning Speed (Preset)

Slower presets → better compression at the same quality. Default: `medium`.

```bash
python compress_video.py --preset slow "video.webm"
```

Available presets (fast → slow):

`ultrafast` · `superfast` · `veryfast` · `faster` · `fast` · **`medium`** · `slow` · `slower` · `veryslow`

### Trimming (Time Range)

Extract a specific time range while compressing:

```bash
# Keep only 10s–20s
python compress_video.py -ss 10 -to 20 "video.webm"

# From 1:30 to end
python compress_video.py -ss 1:30 "video.webm"

# First 45 seconds only
python compress_video.py -to 45 "video.webm"
```

### Full Example

```bash
python compress_video.py --crf 20 --preset slow -o ~/Desktop "experiment.webm"
python compress_video.py -ss 10 -to 20 --crf 28 "recording.webm"
```

---

## CLI Reference

```
usage: compress_video.py [-h] [-o OUTPUT_DIR] [--crf CRF] [--preset PRESET]
                        [-ss START] [-to END] input [input ...]

positional arguments:
  input                 Input video file(s)

options:
  -h, --help            Show this help message and exit
  -o, --output-dir DIR  Output directory (default: ~/Videos/compressedmp4)
  --crf N               CRF value 0-51, lower = better quality (default: 23)
  --preset P            Encoding speed preset (default: medium)
  -ss START             Start time (e.g. 10, 0:10, 00:00:10)
  -to END               End time (e.g. 20, 0:20, 00:00:20)
```

---

## Tips for Paper Submissions

- **Start with `--crf 23`** (default). If the file is still too large, increase to 28 or 30.
- **Use `--preset slow`** if you have time — it squeezes out ~10-20% more compression at the same CRF.
- Most conferences accept **H.264 MP4**, which is exactly what this tool outputs.
- Check your conference's size limit (commonly 50 MB or 100 MB) and adjust CRF accordingly.

---

## Contributing

Issues and PRs are welcome! This is a simple tool — if you have ideas for useful features (e.g. target file-size mode, batch folder processing), feel free to open an issue.

## License

[MIT](LICENSE)
