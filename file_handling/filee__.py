path = r"D:\dsa py\file_handling\file.txt"

with open(path, "w", encoding="utf-8") as file:
    file.write("I AM TESTING FILE REPLACEMENT")

print("File updated successfully!")

with open(path, "r", encoding="utf-8") as file:
    print("File content:", file.read())