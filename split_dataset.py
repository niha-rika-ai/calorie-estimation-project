import os
import random
import shutil

SOURCE_DIR = "dataset_raw"
TRAIN_DIR = "dataset/train"
TEST_DIR = "dataset/test"

classes = os.listdir(SOURCE_DIR)

for cls in classes:

    images = os.listdir(os.path.join(SOURCE_DIR, cls))

    random.shuffle(images)

    train_images = images[:100]
    test_images = images[100:120]

    os.makedirs(os.path.join(TRAIN_DIR, cls), exist_ok=True)
    os.makedirs(os.path.join(TEST_DIR, cls), exist_ok=True)

    for img in train_images:

        src = os.path.join(SOURCE_DIR, cls, img)
        dst = os.path.join(TRAIN_DIR, cls, img)

        shutil.copy(src, dst)

    for img in test_images:

        src = os.path.join(SOURCE_DIR, cls, img)
        dst = os.path.join(TEST_DIR, cls, img)

        shutil.copy(src, dst)

print("Dataset split completed!")