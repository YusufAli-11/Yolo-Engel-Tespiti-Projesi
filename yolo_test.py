# -*- coding: utf-8 -*-
"""
Created on Wed Mar  4 17:07:46 2026

@author: yusuf
"""

import os
import cv2
from ultralytics import YOLO

def test_model():

    # Eğittiğimiz en iyi modeli yükle
    model = YOLO("runs/detect/train/weights/best.pt")

    # Test image klasörü
    test_folder = "data/test/images"

    # Çıktı klasörü oluştur
    output_folder = "test_outputs"
    os.makedirs(output_folder, exist_ok=True)

    # Tüm test görüntülerini gez
    for img_name in os.listdir(test_folder):

        img_path = os.path.join(test_folder, img_name)

        # Tahmin yap
        results = model(img_path)

        # Bounding box çizilmiş görüntüyü al
        annotated_img = results[0].plot()

        # Kaydet
        save_path = os.path.join(output_folder, img_name)
        cv2.imwrite(save_path, annotated_img)

        print(f"{img_name} işlendi")

    print("✅ Tüm test görüntüleri işlendi!")

if __name__ == "__main__":
    test_model()