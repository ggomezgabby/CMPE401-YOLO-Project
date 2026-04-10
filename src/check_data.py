import os

# Set your paths here
image_dir = r"C:\Users\ggome\Documents\Project1_Folder\datasets\VisDrone\images\train"
label_dir = r"C:\Users\ggome\Documents\Project1_Folder\datasets\VisDrone\labels\train"

images = {os.path.splitext(f)[0] for f in os.listdir(image_dir) if f.endswith(('.jpg', '.png', '.jpeg'))}
labels = {os.path.splitext(f)[0] for f in os.listdir(label_dir) if f.endswith('.txt')}

missing_labels = images - labels
missing_images = labels - images

print(f"Checking {len(images)} images and {len(labels)} labels...")

if not missing_labels and not missing_images:
    print("✅ Perfect Match! All images have labels and all labels have images.")
else:
    if missing_labels:
        print(f"❌ {len(missing_labels)} images are missing a .txt label file!")
        print(f"Example missing: {list(missing_labels)[:3]}")
    if missing_images:
        print(f"❌ {len(missing_images)} labels are missing their .jpg image file!")
        print(f"Example missing: {list(missing_images)[:3]}")