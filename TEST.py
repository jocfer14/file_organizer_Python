import os
import shutil

FOLDER_TO_CLEAN="C:/Users/jocel/Downloads"
EXTENSION_MAP={
    ".pdf" :"PDFS",
    ".jpg" : "Images",
    ".jpeg" :"Images",
    ".png"  : "Images",
    ".docx" : "Documents",
    ".doc"  : "Documents",
    ".txt"  : "Text files",
    ".mp4"  : "Videos",
    ".mov"  : "Videos",
    ".mp3"  :"Audio",
    ".zip"  : "Archives",
    ".xlsx" :"Spreadsheets",
    ".csv"  : "Spreadsheets", 
}
def clean_folder(folder_path):
    #It will check if the folder exists in the computer,if not will display a message
    if not os.path.exists(folder_path):
        print(f"Folder not found:{folder_path}")
        return
    #return a list of everything inside the folder and we stored by folder_path
    files= os.listdir(folder_path) 
    for item in files:
        #safely combined  a folder path and a file name into a full path
        item_path=os.path.join(folder_path,item)
        if os.path.isfile(item_path):
            #extension means multiple assigments
            _, extension= os.path.splitext(item)
            extension=extension.lower()
            folder_name=EXTENSION_MAP.get(extension,"OTHERS")
            destination_folder= os.path.join(folder_path,folder_name)
            #creates the destination folder (and any parent folders needed)
            os.makedirs(destination_folder,exist_ok=True)
            destination_path=os.path.join(destination_folder,item)
            shutil.move(item_path,destination_path)
            print(f"Moved:{item}→{folder_name}/")
            print("\nDone!Your folder has been cleaned.")
clean_folder(FOLDER_TO_CLEAN)

