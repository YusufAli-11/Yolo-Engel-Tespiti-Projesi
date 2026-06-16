from ultralytics import YOLO

def train_model():

    # Small model yükle
    model = YOLO("yolov8s.pt")
    model.train(resume=True)
    
    # Eğitimi başlat
    model.train(
        data="data.yaml",
        epochs=50,
        imgsz=640,
        batch=8,              # 4GB GPU için güvenli
        project="runs/detect",
        name="yolo_small_train",
        exist_ok=True,
        device=0              # GPU kullan
    )

if __name__ == "__main__":
    train_model()