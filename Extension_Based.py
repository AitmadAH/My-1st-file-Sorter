import os
import shutil
import subprocess

def make_visible(file_path):
    """Windows: remove hidden and system attributes so file is visible."""
    try:
        subprocess.run(["attrib", "-H", "-S", file_path], check=True)
    except Exception as e:
        print(f"⚠ Could not change attributes for {file_path}: {e}")

def file_sorter():
    path = input("Enter the folder path to sort: ").strip()

    if not os.path.isdir(path):
        print("❌ Invalid path")
        return

    # "All" folder in the same parent directory
    parent_path = os.path.dirname(path)
    all_folder = os.path.join(parent_path, "All")
    if not os.path.exists(all_folder):
        os.mkdir(all_folder)

    moved_files = 0

    # Walk through all files recursively
    for root, dirs, files in os.walk(path):
        # Skip the "All" folder itself
        if all_folder.startswith(root):
            continue

        for file in files:
            file_path = os.path.join(root, file)

            # Get file extension
            ext = os.path.splitext(file)[1].lower()
            if ext == "":
                ext = "No_Extension"

            # Folder name inside All (remove dot from extension)
            ext_folder = os.path.join(all_folder, ext.replace(".", ""))
            if not os.path.exists(ext_folder):
                os.mkdir(ext_folder)

            # Destination path (avoid overwrite)
            dest_path = os.path.join(ext_folder, file)
            counter = 1
            while os.path.exists(dest_path):
                name, extension = os.path.splitext(file)
                dest_path = os.path.join(ext_folder, f"{name}_{counter}{extension}")
                counter += 1

            # Move file
            shutil.move(file_path, dest_path)

            # Make file visible (remove hidden/system attributes)
            make_visible(dest_path)

            moved_files += 1
            print(f"Moved: {file_path} → {dest_path}")

    print(f"\n✅ Total {moved_files} files sorted successfully inside '{all_folder}'!")

# ---------- RUN ----------
file_sorter()
