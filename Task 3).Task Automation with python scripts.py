import os
import shutil
def move_files(source_folder, destination_folder):
    if not os.path.exists(source_folder):
        print("Source folder does not exist!")
        return

    os.makedirs(destination_folder, exist_ok=True)
    moved = 0

    for file in os.listdir(source_folder):
        if file.lower().endswith(".jpg"):
            src = os.path.join(source_folder, file)
            dst = os.path.join(destination_folder, file)
            try:
                shutil.move(src, dst)
                print(f"Moved: {file}")
                moved += 1
            except Exception as e:
                print(f"Error moving {file}: {e}")
    print("\n========== Summary ==========")
    print(f"Files moved successfully: {moved}")
    print("Automation completed.")

source = input("Enter Source Folder: ")
destination = input("Enter Destination Folder: ")
move_files(source, destination)
