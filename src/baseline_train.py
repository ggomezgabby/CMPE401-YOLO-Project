from ultralytics import YOLO

if __name__ == '__main__':
    # Load the newest YOLOv11 nano 
    model = YOLO('yolo11n.pt') 

    # Train for 50 epochs
    model.train(
        data='VisDrone.yaml', 
        epochs=20, # 50 or 20
        imgsz=640,  # 832 or 640
        device='cpu' 
    ) 
