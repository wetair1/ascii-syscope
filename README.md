# ascii-syscope

ASCII curses dashboard for quick system monitoring in the terminal.

## Features

- Live CPU usage
- RAM usage bar
- Disk usage bar
- Load average and uptime
- Pure Python stdlib
- No external dependencies

## Usage

```bash
python3 main.py
```

Press `q` to quit.

## Notes

Designed for Linux terminals. System data is read from `/proc` and standard library calls.
