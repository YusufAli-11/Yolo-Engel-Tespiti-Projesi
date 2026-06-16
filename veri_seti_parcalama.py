# -*- coding: utf-8 -*-
"""
Created on Tue Mar  3 22:51:46 2026

@author: yusuf
"""

import os
import random
import shutil

# Ana klasör
root = "export"

images_path = os.path.join(root, "images")
labels_path = os.path.join(root, "labels")

images = os.listdir(images_path)
images = [img for img in images if img.endswith((".jpg", ".png"))]

random.shuffle(images)

# 5000 seç
selected = images[:5000]

# split
train = selected[:2500]
val   = selected[2500:3750]
test  = selected[3750:5000]

for split_name, split_data in [("train", train), ("val", val), ("test", test)]:
    os.makedirs(f"data/{split_name}/images", exist_ok=True)
    os.makedirs(f"data/{split_name}/labels", exist_ok=True)

    for img in split_data:
        label = os.path.splitext(img)[0] + ".txt"

        shutil.copy(os.path.join(images_path, img),
                    f"data/{split_name}/images/{img}")

        if os.path.exists(os.path.join(labels_path, label)):
            shutil.copy(os.path.join(labels_path, label),
                        f"data/{split_name}/labels/{label}")

print("Bölme işlemi tamamlandı.")