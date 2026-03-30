import os
from pathlib import Path
from datetime import datetime

def rename_files():
    folder = Path(r"C:\Users\wslid\Documents\d365_audio")

    if not folder.is_dir():
        print(f"Error: Folder not found → {folder}")
        return

    print(f"Processing folder: {folder}\n")

    for file in folder.iterdir():
        if not file.is_file():
            continue  # Skip subfolders 

        try:
            # modification time (more reliable for audio files)
            timestamp = file.stat().st_mtime
            
           
            dt = datetime.fromtimestamp(timestamp)
            new_name = dt.strftime("d365-audio-%Y-%m-%d_%H-%M-%S.m4a")

            new_path = folder / new_name

            # Handle duplicate filenames
            counter = 1
            original_new_name = new_name
            while new_path.exists():
                new_name = f"{original_new_name[:-4]}_{counter:02d}.m4a"
                new_path = folder / new_name
                counter += 1

            # Rename
            os.rename(file, new_path)
            print(f"✅ Renamed: {file.name} → {new_name}")

        except Exception as e:
            print(f"❌ Failed to rename {file.name}: {e}")

    print("\nRenaming completed!")

# Run funtion
if __name__ == "__main__":
    rename_files()


    
