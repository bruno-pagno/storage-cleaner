#!/usr/bin/env python3

import os
import pathlib
import sys
import time
import threading
import shutil

CANDIDATES = [
    '/var/log',
    '/Library/Logs',
    str(pathlib.Path.home() / 'Library' / 'Logs'),

    '/private/var/tmp',
    '/private/tmp',
    '/private/var/log',

    # Cache folders
    str(pathlib.Path.home() / 'Library' / 'Caches'),
    '/Library/Caches',
    '/System/Library/Caches',  # safe but unnecessary; macOS manages this

    # Browser caches
    str(pathlib.Path.home() / 'Library' / 'Caches' / 'Google' / 'Chrome'),
    str(pathlib.Path.home() / 'Library' / 'Caches' / 'com.apple.Safari'),

    # Safari WebKit caches
    str(pathlib.Path.home() / 'Library' / 'WebKit' / 'com.apple.Safari'),
    str(pathlib.Path.home() / 'Library' / 'Caches' / 'Safari'),

    # Xcode junk (if installed)
    str(pathlib.Path.home() / 'Library' / 'Developer' / 'Xcode' / 'DerivedData'),
    str(pathlib.Path.home() / 'Library' / 'Developer' / 'Xcode' / 'iOS DeviceSupport'),
    str(pathlib.Path.home() / 'Library' / 'Developer' / 'Xcode' / 'Archives'),

    # Homebrew cache
    '/usr/local/Homebrew/Library/Homebrew/cache',
    '/opt/homebrew/Library/Homebrew/cache',

    # Python caches
    str(pathlib.Path.home() / 'Library' / 'Caches' / 'pypoetry'),
    str(pathlib.Path.home() / 'Library' / 'Caches' / 'pip'),
    str(pathlib.Path.home() / 'Library' / 'Caches' / 'python'),

    # Node/npm/pnpm/yarn caches
    str(pathlib.Path.home() / '.npm'),
    str(pathlib.Path.home() / '.cache' / 'npm'),
    str(pathlib.Path.home() / '.cache' / 'pnpm'),
    str(pathlib.Path.home() / '.cache' / 'yarn'),

    # VS Code / Cursor caches
    str(pathlib.Path.home() / 'Library' / 'Application Support' / 'Code' / 'CachedData'),
    str(pathlib.Path.home() / 'Library' / 'Application Support' / 'Cursor' / 'CachedData'),

    # Temp folder inside /var/folders (safe subfolder only)
    '/private/var/folders/*/*/T',  # pattern match; only the T folder is safe to clear

    str(pathlib.Path.home() / 'Downloads'),
]


def get_dir_size(path):
    total = 0
    for dirpath, _, filenames in os.walk(path, onerror=lambda e: None):
        for f in filenames:
            fp = os.path.join(dirpath, f)
            try:
                total += os.path.getsize(fp)
            except OSError:
                pass
    return total


def log_folder_size(folder, size_bytes):
    if size_bytes == 0:
        print(f" -> {folder}: EMPTY")
        return

    MB = 2 ** 20
    GB = 2 ** 30

    mb = size_bytes / MB
    if mb >= 1024:
        gb = size_bytes / GB
        print(f" -> {folder}: {gb:.2f} GB")
    else:
        print(f" -> {folder}: {mb:.2f} MB")

def print_spinner(message, func, *args, **kwargs):
    stop_flag = threading.Event()
    result = [None]

    def spinner():
        spin = '|/-\\'
        idx = 0
        while not stop_flag.is_set():
            sys.stdout.write(f"\r{message} {spin[idx % len(spin)]}")
            sys.stdout.flush()
            idx += 1
            time.sleep(0.1)
        sys.stdout.write(f"\rResults found:" + " " * 40 + "\n")

    t = threading.Thread(target=spinner)
    t.start()
    try:
        result[0] = func(*args, **kwargs)
    finally:
        stop_flag.set()
        t.join()
    return result[0]


def scan_folders():
    grand_total = 0
    folder_sizes = []
    for folder in CANDIDATES:
        if not os.path.exists(folder):
            continue
        size = get_dir_size(folder)
        grand_total += size
        folder_sizes.append((folder, size))
    folder_sizes.sort(key=lambda x: x[1], reverse=True)
    return folder_sizes, grand_total


def empty_folder(path):
    # Remove all files and subdirectories in the given folder
    for filename in os.listdir(path):
        file_path = os.path.join(path, filename)
        try:
            if os.path.isfile(file_path) or os.path.islink(file_path):
                os.unlink(file_path)
            elif os.path.isdir(file_path):
                shutil.rmtree(file_path)
        except Exception as e:
            print(f"Failed to delete {file_path}: {e}")

def main():
    print("--------------------------------------------------")
    folder_sizes, grand_total = print_spinner(
        "\t-> Scanning possible storage folders to reclaim space",
        scan_folders)

    for folder, size in folder_sizes:
        log_folder_size(folder, size)
    print()
    print(f"\tTotal reclaimable space: {grand_total/(2 ** 30):.2f} GB")

    answer = input("\nDo you want to reclaim this space by emptying these folders? (y/N): ").strip().lower()
    if answer == 'y':
        print("\nReclaiming space...")
        for folder, size in folder_sizes:
            if os.path.exists(folder):
                empty_folder(folder)
        print("All candidate folders have been emptied.")
    else:
        print("No action taken. Exiting.")
        exit(0)


if __name__ == "__main__":
    main()
