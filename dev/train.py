from ultralytics import YOLO
import os

def train_model(data_path, weights_path="runs/detect/train/weights/best.pt", epochs=50, imgsz=1280):
    """
    Train YOLO model if weights don't exist, otherwise load existing weights.
    """
    if os.path.exists(weights_path):
        print(f"Loading existing weights from {weights_path}")
        model = YOLO(weights_path)
    else:
        print("Training new model...")
        model = YOLO("yolov8x.pt") # yolov8x is biggest model
        model.train(data=data_path, 
            epochs=epochs, 
            imgsz=imgsz, 
            project="parking_spots", 
            device=0, 
            batch=4,    # Kleiner anfangen, wenn GPU Speicher voll läuft
            workers=2)  # Entlastet den RAM (64GB sind fast voll!)
        print(f"Model trained and saved to default weights path")
    return model

def evaluate_images(model, source, show=False, save=False):
    """
    Perform prediction on given image(s) with the trained model.
    """
    results = model.predict(source=source, show=show, save=save)
    return results

if __name__ == "__main__":
    data_yaml = r"C:\Users\noel.seifert\Documents\personal\uni\applied-robotics\docs\pics\YOLODataset\dataset.yaml"


    weights_file = "runs/detect/train/weights/best.pt"

    # Train or load model
    model = train_model(data_path=data_yaml, weights_path=weights_file, epochs=50, imgsz=1280)

    # Evaluate on a single image or directory
    # image_source = "D:/personal/uni/applied_robotics/docs/pics/YOLODataset/images/val/DJI_20251024091633_0026_D_44cdcdd4.JPG"
    # evaluate_images(model, source=image_source, show=False)  # use show=False to avoid OpenCV GUI errors