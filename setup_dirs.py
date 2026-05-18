import os
import sys

# Create directory structure
dirs = [
    "config",
    "email_service",
    "ai_service",
    "job_analyzer",
    "database",
    "dashboard",
    "utils"
]

base_path = r"d:\Python\Mail_sorter"

for dir_name in dirs:
    dir_path = os.path.join(base_path, dir_name)
    os.makedirs(dir_path, exist_ok=True)
    # Create __init__.py in each directory
    init_file = os.path.join(dir_path, "__init__.py")
    open(init_file, 'a').close()
    print(f"Created: {dir_path}")

print("Directory structure created successfully!")
