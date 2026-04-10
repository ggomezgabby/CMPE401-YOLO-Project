import os
from PIL import Image

def convert_visdrone_to_yolo(img_path, label_path, output_path):
    if not os.path.exists(output_path):
        os.makedirs(output_path)

    for filename in os.listdir(label_path):
        if not filename.endswith('.txt'): continue
        
        # Open image to get width/height for normalization
        img_name = filename.replace('.txt', '.jpg')
        with Image.open(os.path.join(img_path, img_name)) as img:
            width, height = img.size

        with open(os.path.join(label_path, filename), 'r') as f:
            lines = f.readlines()

        yolo_labels = []
        for line in lines:
            data = line.strip().split(',')
            if len(data) < 8: continue
            
            # VisDrone format: <bbox_left>,<bbox_top>,<bbox_width>,<bbox_height>,<score>,<object_category>,<truncation>,<occlusion>
            # YOLO wants: <category> <x_center> <y_center> <width> <height>
            
            category = int(data[5]) - 1 # VisDrone is 1-indexed, YOLO is 0-indexed
            if category < 0: continue   # Skip ignored regions
            
            left, top, w, h = map(float, data[:4])
            
            # Normalize values
            x_center = (left + w / 2) / width
            y_center = (top + h / 2) / height
            w_norm = w / width
            h_norm = h / height
            
            yolo_labels.append(f"{category} {x_center:.6f} {y_center:.6f} {w_norm:.6f} {h_norm:.6f}")

        with open(os.path.join(output_path, filename), 'w') as f:
            f.write('\n'.join(yolo_labels))

# RUN CONVERSION FOR TRAIN AND VAL
base = "datasets/VisDrone"
convert_visdrone_to_yolo(f"{base}/images/train", f"{base}/labels/train", f"{base}/labels/train_fixed")
convert_visdrone_to_yolo(f"{base}/images/val", f"{base}/labels/val", f"{base}/labels/val_fixed")
print("Done! Now move files from 'train_fixed' into your main 'train' labels folder.")