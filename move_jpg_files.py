import os
import shutil


source_folder = 'D:/task_automation/source'
destination_folder = 'D:/task_automation/destination'


os.makedirs(destination_folder, exist_ok=True)


for filename in os.listdir(source_folder):
    if filename.lower().endswith('.jpg'):
        full_path = os.path.join(source_folder, filename)
        shutil.move(full_path, os.path.join(destination_folder, filename))

print("✅ All .jpg files have been moved.")
