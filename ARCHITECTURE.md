# Architecture

ascii-syscope is intentionally small and uses only the Python standard library.

## Runtime flow

1. `curses.wrapper(draw)` starts the terminal UI safely.
2. The app reads Linux system data from `/proc` and stdlib helpers.
3. Values are converted into percentages.
4. The screen is redrawn on every refresh tick.
5. Pressing `q` exits the loop.

## Main parts

- `read_cpu()` reads raw CPU counters from `/proc/stat`.
- `cpu_percent()` converts two CPU snapshots into a usage percentage.
- `mem_percent()` reads RAM info from `/proc/meminfo`.
- `bar()` renders numeric values as ASCII progress bars.
- `draw()` owns the curses loop and screen rendering.

## Design rules

- Keep dependencies at zero.
- Keep the UI readable on small terminals.
- Keep Linux-specific code isolated in small functions.
- Prefer simple polling over background threads.
