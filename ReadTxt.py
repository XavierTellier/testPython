import os

# Get the directory where the script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# Build the full path to aaa.txt
file_path = os.path.join(script_dir, "list_students.txt")

# Open and read the file
with open(file_path, "r") as f:
    content = f.read()

print(content)