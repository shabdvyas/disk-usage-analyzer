# disk-usage-analyzer

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

Find out what is eating your disk space. This tool scans any folder and reports the total size, largest subfolders, biggest files, and a breakdown by file type — all in human-readable sizes with visual bars.

## Features

- Recursive scan of any folder with total size and file count
- Top folders ranked by size (including nested folder totals)
- Top individual files ranked by size
- Size breakdown by file extension with file counts
- Human-readable sizes (B, KB, MB, GB, TB) and proportion bars
- Configurable number of entries per section
- No external libraries required

## How to run

Requires Python 3.10 or newer.

```
git clone https://github.com/shabdvyas/disk-usage-analyzer.git
cd disk-usage-analyzer
python disk_usage_analyzer.py
python disk_usage_analyzer.py ~/Downloads --top 20
```

## Author

Shabd Vyas — AI Engineer

- Website: https://shabdvyas.in
- LinkedIn: https://www.linkedin.com/in/shabdvyas
