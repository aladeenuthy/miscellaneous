import os

file_path = os.getcwd()
for folder, sub_folders, files in os.walk(file_path):
    print(f"Folder currently in: {folder}")
    print()
    print("Subfolders:")
    for sub_folder in sub_folders:
        print(f"\t Subfolder: {sub_folder}")
    print()
    print("Files: ")
    for file in files:
        print(f"\t File: {file}")