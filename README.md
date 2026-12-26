# JPG File Organizer — Task 3

A beginner-friendly Python automation script that moves `.jpg` and `.jpeg`
files from a source folder into a destination folder.

## Features
- Takes source and destination folder paths from the user.
- Checks that the source folder exists.
- Creates the destination folder if it does not exist.
- Finds JPG/JPEG files (case-insensitive).
- Moves files using `shutil`.
- Avoids overwriting files with the same name.
- Prints a summary of moved and skipped files.

## Requirements
- Python 3.8 or newer
- No external packages required

## Run
Open a terminal in this folder and execute:

```bash
python main.py
```

Enter full folder paths when prompted.

### Windows example
- Source: `C:\Users\YourName\Pictures\ToSort`
- Destination: `C:\Users\YourName\Pictures\JPG_Organized`

## Concepts used
- `os`: folder checks, listing files, and creating folders.
- `shutil`: moving files.
- File/folder handling, loops, conditions, functions, and input/output.

## Safety
The script moves files rather than copying them. Test it with sample images
first. It scans only the selected folder, not its subfolders.
