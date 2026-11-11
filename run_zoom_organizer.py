import os
import shutil

from pathlib import Path
from file_organizer import move_zoom_m4a_files
from rename_file_datestamp import rename_files

def main():

    move_zoom_m4a_files()

    rename_files()

if __name__ == "__main__":
    main()

# move file
# rename file (once moved)
# transcribe ? 
# convert to mp3 ? 
# future - upload to google drive 