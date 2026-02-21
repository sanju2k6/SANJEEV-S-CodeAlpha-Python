import os
import shutil

def move_image_files(source_folder, destination_folder):
    image_extensions = (".jpg", ".jpeg", ".png", ".webp")
    moved_count = 0

    try:
        
        if not os.path.exists(source_folder):
            print("❌ Source folder does not exist.")
            return

        os.makedirs(destination_folder, exist_ok=True)

        
        for file in os.listdir(source_folder):
            if file.lower().endswith(image_extensions):
                src_path = os.path.join(source_folder, file)
                dest_path = os.path.join(destination_folder, file)

                shutil.move(src_path, dest_path)
                moved_count += 1

        if moved_count == 0:
            print("⚠️ No image files found to move.")
        else:
            print(f"✅ {moved_count} image file(s) moved successfully!")

    except PermissionError:
        print("❌ Permission denied. Close any open files and try again.")
    except Exception as e:
        print("❌ Unexpected error:", e)



print("📁 Image File Automation Script")

source = input("Enter source folder path: ")
destination = input("Enter destination folder path: ")

move_image_files(source, destination)