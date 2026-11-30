import os
import datetime
import shutil
directoryData = {}

categories = {
    ".jpg" : "Pictures",
    ".jpeg" : "Pictures",
    ".png" : "Pictures",   
    ".webp" : "Pictures",     
    ".gif" : "Pictures",
    ".exe" : "Executables",
    ".bat" : "Executables",
    ".msi" : "Executables",
    ".jar" : "Executables",
    ".mp4" : "Video",
    ".mov" : "Video",
    ".mp3" : "Sound",
    ".pdf" : "Documents",
    ".docx" : "Documents",
    ".csv" : "Documents",
    ".md" : "Documents",
    ".xlsx" : "Documents",
    ".rar" : "Compressed folders",
    ".zip" : "Compressed folders",
    ".7z" : "Compressed folders",


}

def sortDirectory():
    directoryList = os.listdir()
    for currentFileName in directoryList:
        name , currentFileExtension = os.path.splitext(currentFileName)
        full_name = name + currentFileExtension
        currentFilePath = os.path.abspath(currentFileName)
        currentFileSize = os.path.getsize(currentFileName)
        lastmodified = os.path.getmtime(currentFileName)
        filedata = [currentFileSize, lastmodified, currentFileExtension.casefold(), full_name]
        directoryData[currentFilePath] = filedata
    for filepath, data in directoryData.items():
        print(f"path: {filepath} , size: {data[0]} , last accessed: {datetime.date.fromtimestamp((data[1]))} , extension: {data[2]}")
        if os.path.isfile(filepath):
            if data[2] in categories:
                folder = categories[data[2]]
                cel = os.path.join(folder, data[3])
                if os.path.exists(cel):
                    print("file already exists, skip")
                else:
                    os.makedirs(folder, exist_ok=True)
                    shutil.move(filepath, folder)

sortDirectory()