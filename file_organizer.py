import os
import shutil

from pathlib import Path
import datetime

def move_zoom_m4a_files() -> None:

    zoom_folder = Path(r"C:\Users\wslid\Documents\Zoom")
    destination_folder = zoom_folder.parent / "d365_audio"
    
    if not zoom_folder.is_dir():
        print(f"Error: Zoom folder not found → {zoom_folder}")
        return
    
    destination_folder.mkdir(exist_ok=True)
    print(f"Collecting .m4a files from: {zoom_folder}\n")
    print(f"→ Moving them to: {destination_folder}\n")

    for src_path in zoom_folder.rglob("*.m4a"):
        if not src_path.is_file():
            continue

        filename = src_path.name 
        timestamp = filename.stat().st_ctime
        dest_path = destination_folder / filename
        old_name = filename
        new_name = f"{timestamp}.m4a"
        os.rename(old_name, new_name) 

        try:
            shutil.move(src_path, dest_path)
            print(f"Moved: {src_path.relative_to(zoom_folder)} → {dest_path.name}")
        except Exception as e:
            print(f"Failed: {filename}  →  {e}") 

    print("Finished moving Zoom .m4a files")

if __name__ == "__main__":
    move_zoom_m4a_files()


# version 2: rename files in destination_folder with date created 