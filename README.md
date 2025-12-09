# Clean Storage

**Clean Storage** is a Python CLI tool that scans your system for common folders where cache, logs, and temporary files accumulate (such as `~/Library/Caches`, `/var/log`, downloads, and developer junk). It calculates how much disk space you can reclaim and optionally empties the contents of these folders, helping you rapidly free up space on your Mac.

## Features

- Scans a curated list of safe-to-clean folders commonly used by macOS and popular applications.
- Displays a summary of how much space each folder occupies.
- Prompts the user to automatically empty the contents of all candidate folders in one go.

## Installation

1. **Clone this repository**:
   
    git clone https://github.com/yourusername/clean-storage.git
    cd clean-storage
    2. **(Optional) Create a virtual environment**:
   
    python3 -m venv venv
    source venv/bin/activate
    3. **Usage as a CLI Tool**:
    Make the script executable:
   
    chmod +x storage_scan.py
        Then, you can run it from the project folder with:
   
    ./storage_scan.py
        Or, use directly with Python:
   
    python3 storage_scan.py
    4. **(Optional) Install system-wide (UNIX-based systems):**
    You can symlink or copy the script to a directory in your PATH, for example:
   
    sudo ln -s $PWD/storage_scan.py /usr/local/bin/clean-storage
        And then just run:
   
    clean-storage
    ## Notes

- This tool is designed for macOS, but some paths may also exist on Linux.
- Removing content from system folders may require administrative privileges.  
- Review which folders are scanned by editing the `CANDIDATES` list in `storage_scan.py`.

## Disclaimer

**Use at your own risk.** The tool only deletes the contents of pre-determined cache and temporary folders, but you should always review the list and double-check before deletion.  
No files are deleted unless you confirm at the prompt.

---

Enjoy your reclaimed space!