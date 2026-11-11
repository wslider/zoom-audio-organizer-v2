# Zoom M4A Audio Collector

A simple Python script that finds all `.m4a` audio files created by Zoom (usually meeting recordings) anywhere inside your Zoom folder and moves them into a single flat folder for easier access and archiving.

**Most common use case:**  
You record many Zoom meetings → dozens of dated subfolders appear in `Documents\Zoom` → you want **one clean folder** with all the audio files.

## Features (Version 1)

- Recursively searches all subfolders inside your Zoom directory
- Moves every `.m4a` file to a single destination folder located next to the `Zoom` folder (in `Documents`)
- Prints clear feedback showing which meeting folder each file came from
- Handles basic errors (missing folder, permission issues, etc.)
- Automatically creates the destination folder if it doesn't exist

**Planned for Version 2:**
- Rename files using the file's creation or last-modified date (and optionally the meeting folder name) to avoid name collisions and make chronological sorting natural  
  Example desired name: `2025-03-10_14-35_Meeting-with-Team.m4a`

## Folder Structure Example

**Before running the script**

```
C:\Users\wslid\Documents\
├── Zoom\
│   ├── 2025-03-10  Meeting with Team\
│   │   └── audio.m4a
│   ├── 2025-03-12  Client Call\
│   │   └── audio.m4a
│   └── 2025-03-15  Training Session\
│       └── audio.m4a
└── (other folders)
```

**After running the script (Version 1)**

```
C:\Users\wslid\Documents\
├── Zoom\                   ← original subfolders remain, but .m4a files are gone
├── d365_audio\
│   ├── audio.m4a
│   ├── audio (1).m4a       ← basic conflict handling (number appended)
│   └── audio (2).m4a
└── (other folders)
```

## Requirements

- Python 3.6 or newer
- No external packages required (only uses built-in modules: `os`, `shutil`, `pathlib`)

## Usage

1. Save the code below as `move-zoom-m4a.py` (or any name you prefer)
2. (Optional) If your Zoom folder is in a different location, edit this line:

   ```python
   zoom_folder = Path(r"C:\Users\wslid\Documents\Zoom")
   ```

3. Run the script:

   - Double-click the file (if `.py` files are associated with Python)
   - Or open a terminal/command prompt and run:

     ```bash
     python run_zoom_organizer.py
     ```

     (or `py run_zoom_organizer.py` on Windows)


```

## Important Notes & Warnings

- The script **moves** files (they are removed from the original Zoom subfolders) and renames them with a timestamp.
- Zoom typically names all audio recordings `audio.m4a` → name conflicts are very common.
- In Version 1, duplicate filenames get a simple `(1)`, `(2)`, etc. suffix.
- Always **back up** important recordings before running the script for the first time.
 
Last updated: November 2026
```

You can copy the entire content above into a file named `README.md` in the same folder as your script.

