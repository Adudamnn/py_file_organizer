
import os 
import shutil
path = input ("enter folder path: ")
files = os.listdir(path)
folders = { 
    "images" : [".jpg", ".png","jpeg"],
    "videos" : [".pdf", ".docx", ",txt"] ,
    "documents" : [".mp4", ".mkv"]
}
for folder in folders:
    folder_path = os.path.join(path, folder)
    if not os.path.exists(folder_path)
        os.mkdir(folder_path)

for file in files:
    file_path = os.path.join(path, file)

    if os.path.isfile(file_path):
        for folder, extensions in folders.items():
            if any(file.endswith(ext) for ext in extensions):
                dest = os.path.join(path, folder, file)
                shutil.move(file_path, dest)

print("Files organized successfully!")