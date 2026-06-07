import pandas as pd
import os
import shutil

base_path = r"C:\Users\NITHISH\Desktop\SkinDiseaseProject\dataset"

metadata = pd.read_csv(os.path.join(base_path, "HAM10000_metadata.csv"))

image_folder_1 = os.path.join(base_path, "HAM10000_images_part_1")
image_folder_2 = os.path.join(base_path, "HAM10000_images_part_2")

organized_folder = os.path.join(base_path, "organized")

os.makedirs(organized_folder, exist_ok=True)

for _, row in metadata.iterrows():

    image_id = row["image_id"]
    label = row["dx"]

    class_folder = os.path.join(organized_folder, label)
    os.makedirs(class_folder, exist_ok=True)

    image_name = image_id + ".jpg"

    source = os.path.join(image_folder_1, image_name)

    if not os.path.exists(source):
        source = os.path.join(image_folder_2, image_name)

    destination = os.path.join(class_folder, image_name)

    if os.path.exists(source):
        shutil.copy(source, destination)

print("Dataset organized successfully!")