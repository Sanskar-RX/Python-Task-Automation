"""Task 3: Move JPG/JPEG files from one folder to another."""
import os
import shutil


def move_jpg_files(source_folder, destination_folder):
    if not os.path.isdir(source_folder):
        print("Error: Source folder does not exist.")
        return

    os.makedirs(destination_folder, exist_ok=True)
    moved_count = 0
    skipped_count = 0

    for filename in os.listdir(source_folder):
        source_path = os.path.join(source_folder, filename)

        if os.path.isfile(source_path) and filename.lower().endswith((".jpg", ".jpeg")):
            destination_path = os.path.join(destination_folder, filename)

            # Never overwrite an existing file.
            if os.path.exists(destination_path):
                print(f"Skipped (already exists): {filename}")
                skipped_count += 1
                continue

            shutil.move(source_path, destination_path)
            print(f"Moved: {filename}")
            moved_count += 1

    print("\n----- SUMMARY -----")
    print(f"JPG/JPEG files moved: {moved_count}")
    print(f"Files skipped: {skipped_count}")
    print("Task completed.")


def main():
    print("=" * 45)
    print("          JPG FILE ORGANIZER")
    print("=" * 45)
    print("Moves JPG/JPEG files from a source folder to a destination folder.")
    print(r'Example: C:\Users\YourName\Pictures\ToSort')

    source = input("\nEnter source folder path: ").strip().strip('"')
    destination = input("Enter destination folder path: ").strip().strip('"')

    if os.path.abspath(source) == os.path.abspath(destination):
        print("Error: Source and destination must be different folders.")
        return

    move_jpg_files(source, destination)


if __name__ == "__main__":
    main()
