import os
import shutil
import random

# === CONFIG ===
source_dir = r"E:\cropdisease\archive\Crop Diseases"
base_output_dir = r"E:\cropdisease\dataset"
train_dir = os.path.join(base_output_dir, "train")
test_dir = os.path.join(base_output_dir, "test")
split_ratio = 0.8  # 80% train, 20% test

# === FUNCTION ===
def split_data():
    if not os.path.exists(train_dir):
        os.makedirs(train_dir)
    if not os.path.exists(test_dir):
        os.makedirs(test_dir)

    for category in os.listdir(source_dir):
        category_path = os.path.join(source_dir, category)
        if not os.path.isdir(category_path):
            continue

        images = os.listdir(category_path)
        random.shuffle(images)

        split_point = int(len(images) * split_ratio)
        train_images = images[:split_point]
        test_images = images[split_point:]

        # Create class folders
        os.makedirs(os.path.join(train_dir, category), exist_ok=True)
        os.makedirs(os.path.join(test_dir, category), exist_ok=True)

        # Move train images
        for img in train_images:
            src = os.path.join(category_path, img)
            dst = os.path.join(train_dir, category, img)
            shutil.copyfile(src, dst)

        # Move test images
        for img in test_images:
            src = os.path.join(category_path, img)
            dst = os.path.join(test_dir, category, img)
            shutil.copyfile(src, dst)

        print(f"✅ Done splitting for class: {category}")

# === RUN ===
split_data()
print("✅ All classes split into train/test folders!")
