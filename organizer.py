
import os
import shutil

FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Audio": [".mp3", ".wav"],
    "Archives": [".zip", ".rar"],
}

def get_category(file_extension):
    for category, extensions in FILE_CATEGORIES.items():
        if file_extension.lower() in extensions:
            return category
    return "Others"

def organize_files(folder_path):
    if not os.path.exists(folder_path):
        print("Invalid folder path")
        return

    file_count = {}

    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)

        if os.path.isfile(file_path):
            _, ext = os.path.splitext(file)
            category = get_category(ext)

            category_path = os.path.join(folder_path, category)

            if not os.path.exists(category_path):
                os.makedirs(category_path)

            destination = os.path.join(category_path, file)

            if os.path.exists(destination):
                name, extension = os.path.splitext(file)
                count = 1
                new_file = f"{name}_{count}{extension}"

                while os.path.exists(os.path.join(category_path, new_file)):
                    count += 1
                    new_file = f"{name}_{count}{extension}"

                destination = os.path.join(category_path, new_file)

            shutil.move(file_path, destination)

            file_count[category] = file_count.get(category, 0) + 1

    print("\n Files Organized Successfully\n")
    for category, count in file_count.items():
        print(f"{category}: {count} files")

if __name__ == "__main__":
    folder = input("Enter folder path to organize: ")
    organize_files(folder)
