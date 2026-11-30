import os


path = input("Enter the path of the directory : ")
check_path = os.path.exists(path)
file_count = 0
folder_count = 0
if check_path:
    if os.path.isdir(path):
        for item in os.listdir(path):
            full_path = os.path.join(path,item)
            if os.path.isfile(full_path):
                print(f"{item} : file")
                file_count += 1
            elif os.path.isdir(full_path):
                print(f"{item} : Folder")
                folder_count += 1
    else:
        print("The path is a file")
else:
    print("Path does not exist")

print(f"Number of files : {file_count}")
print(f"Number of Folders : {folder_count}")