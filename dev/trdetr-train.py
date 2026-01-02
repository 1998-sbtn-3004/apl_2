from ultralytics import RTDETR
import os

def train_model(data_path, weights_path="runs/detect/train/weights/best.pt",
                epochs=150, imgsz=1280):
    """
    Train RT-DETR model if weights don't exist, otherwise load existing weights.
    """
    if os.path.exists(weights_path):
        print(f"Loading existing weights from {weights_path}")
        model = RTDETR(weights_path)
    else:
        print("Training new RT-DETR model...")
        model = RTDETR("rtdetr-l.pt")
        model.train(
            data=data_path,
            epochs=epochs,
            imgsz=imgsz,
            project="parking_spots",
            name="rtdetr-l-150eps-seed-polygon",
            device=0,      # use GPU 0
            batch=0.9,     # auto-batch: uses ~90% GPU memory
            workers=0,     # IMPORTANT: avoid multiprocessing on Windows
            amp=True,      # mixed precision = faster & less VRAM
            cache=False,   # avoid extra pickling complexity
            close_mosaic=10,
            multi_scale=False
        )
        print("RT-DETR model trained and saved to default weights path")
    return model

if __name__ == "__main__":
    data_yaml = r"C:\Users\noel.seifert\Documents\personal\uni\applied-robotics\docs\pics\YOLODataset\dataset.yaml"
    weights_file = "runs/detect/train/weights/best.pt"

    model = train_model(data_path=data_yaml, weights_path=weights_file, epochs=150, imgsz=1280)
