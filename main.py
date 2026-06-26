#!/usr/bin/env python3
import curses, time, os, shutil


def read_cpu():
    with open('/proc/stat') as f:
        parts = list(map(int, f.readline().split()[1:8]))
    idle = parts[3] + parts[4]
    total = sum(parts)
    return idle, total


def cpu_percent(prev, cur):
    idle = cur[0] - prev[0]
    total = cur[1] - prev[1]
    return 0 if total <= 0 else max(0, min(100, 100 * (1 - idle / total)))


def mem_percent():
    data = {}
    with open('/proc/meminfo') as f:
        for line in f:
            k, v = line.split(':', 1)
            data[k] = int(v.strip().split()[0])
    total = data.get('MemTotal', 1)
    avail = data.get('MemAvailable', 0)
    return 100 * (1 - avail / total), total // 1024, avail // 1024


def bar(value, width=40):
    fill = int(width * value / 100)
    return '[' + '#' * fill + '-' * (width - fill) + f'] {value:5.1f}%'


def draw(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(True)
    prev = read_cpu()
    while True:
        time.sleep(0.6)
        cur = read_cpu()
        cpu = cpu_percent(prev, cur)
        prev = cur
        mem, total, avail = mem_percent()
        disk = shutil.disk_usage('/')
        diskp = disk.used / disk.total * 100
        uptime = int(float(open('/proc/uptime').read().split()[0]))
        load = open('/proc/loadavg').read().split()[:3]
        stdscr.erase()
        h, w = stdscr.getmaxyx()
        stdscr.addstr(0, 2, 'ASCII SYSCOPE - q to quit')
        stdscr.addstr(2, 2, 'CPU  ' + bar(cpu, min(42, w-18)))
        stdscr.addstr(3, 2, 'RAM  ' + bar(mem, min(42, w-18)) + f'  {total-avail}/{total} MB')
        stdscr.addstr(4, 2, 'DISK ' + bar(diskp, min(42, w-18)) + f'  {disk.used//2**30}/{disk.total//2**30} GB')
        stdscr.addstr(6, 2, f'Load average: {load[0]} {load[1]} {load[2]}')
        stdscr.addstr(7, 2, f'Uptime: {uptime//3600}h {(uptime%3600)//60}m')
        for y in range(9, min(h-1, 18)):
            stdscr.addstr(y, 2, '|' + ' ' * max(1, w-6) + '|')
        ch = stdscr.getch()
        if ch in (ord('q'), ord('Q')):
            break


if __name__ == '__main__':
    curses.wrapper(draw)
