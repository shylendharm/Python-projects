import os
import shutil

file = os.listdir(r"C:\Users\shyle\Downloads")

for i in file:
    if i.endswith(".pdf"):
        if not os.path.exists(r"C:\Users\shyle\Downloads\pdf"):
            os.makedirs(r"C:\Users\shyle\Downloads\pdf")
        shutil.move(r"C:\Users\shyle\Downloads" + "\\" + i, r"C:\Users\shyle\Downloads\pdf" + "\\" + i)
    elif i.endswith(".jpg") or i.endswith(".jpeg") or i.endswith(".png"):
        if not os.path.exists(r"C:\Users\shyle\Downloads\images"):
            os.makedirs(r"C:\Users\shyle\Downloads\images")
        shutil.move(r"C:\Users\shyle\Downloads" + "\\" + i, r"C:\Users\shyle\Downloads\images" + "\\" + i)
    elif i.endswith(".docx") or i.endswith(".doc"):
        if not os.paht.exists(r"C:\Users\shyle\Downloads\documents"):
            os.maksdirs(r"C:\Users\shyle\Downloads\documents")
        shutil.move(r"C:\Users\shyle\Downloads" + "\\" + i, r"C:\Users\shyle\Downloads\documents" + "\\" + i)
    elif i.endswith(".mp4") or i.endswith(".avi") or i.endswith(".mkv"):
        if not os.path.exists(r"C:\Users\shyle\Downloads\videos"):
            os.makedirs(r"C:\Users\shyle\Downloads\videos")
        shutil.move(r"C:\Users\shyle\Downloads" + "\\" + i, r"C:\Users\shyle\Downloads\videos" + "\\" + i)
    elif i.endswith(".mp3") or i.endswith(".wav") or i.endswith(".flac"):
        if not os.path.exists(r"C:\Users\shyle\Downloads\music"):
            os.makedirs(r"C:\Users\shyle\Downloads\music")
        shutil.move(r"C:\Users\shyle\Downloads" + "\\" + i, r"C:\Users\shyle\Downloads\music" + "\\" + i)
    elif i.endswith(".zip") or i.endswith(".rar") or i.endswith(".7z"):
        if not os.path.exists(r"C:\Users\shyle\Downloads\archives"):
            os.makedirs(r"C:\Users\shyle\Downloads\archives")
        shutil.move(r"C:\Users\shyle\Downloads" + "\\" + i, r"C:\Users\shyle\Downloads\archives" + "\\" + i)
    else:
        if not os.path.exists(r"C:\Users\shyle\Downloads\Others"):
            os.makedirs(r"C:\Users\shyle\Downloads\Others")
        shutil.move(r"C:\Users\shyle\Downloads" + "\\" + i, r"C:\Users\shyle\Downloads\Others" + "\\" + i)