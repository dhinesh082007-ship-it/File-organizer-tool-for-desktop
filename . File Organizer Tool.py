import tkinter as tk
from tkinter import filedialog
import os
import shutil

# File categories
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Music": [".mp3", ".wav"]
}

def organize_files(folder_path):
    moved_count = 0

    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)

        if os.path.isfile(file_path):
            moved = False

            for category, extensions in FILE_TYPES.items():
                if file.lower().endswith(tuple(extensions)):
                    category_folder = os.path.join(folder_path, category)

                    if not os.path.exists(category_folder):
                        os.makedirs(category_folder)

                    shutil.move(file_path, os.path.join(category_folder, file))
                    moved = True
                    moved_count += 1
                    break

            if not moved:
                other_folder = os.path.join(folder_path, "Others")
                if not os.path.exists(other_folder):
                    os.makedirs(other_folder)

                shutil.move(file_path, os.path.join(other_folder, file))
                moved_count += 1

    return moved_count


def select_folder():
    folder = filedialog.askdirectory()
    if folder:
        count = organize_files(folder)
        status_label.config(text=f"{count} files organized successfully!")


# GUI Window
root = tk.Tk()
root.title("File Organizer Tool")
root.geometry("400x250")

title_label = tk.Label(root, text="File Organizer Tool", font=("Arial", 16))
title_label.pack(pady=10)

btn = tk.Button(root, text="Select Folder", command=select_folder)
btn.pack(pady=20)

status_label = tk.Label(root, text="", fg="green")
status_label.pack()

root.mainloop()