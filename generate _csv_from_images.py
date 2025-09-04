import os
import cv2
import numpy as np
import pandas as pd
from ultralytics import YOLO

# Load YOLOv8 pose model
pose_model = YOLO("yolov8n-pose.pt")

# Path to your dataset
dataset_path = r"C:\Users\pc\OneDrive\Desktop\yoga by python\images"
csv_rows = []

# Loop through each pose folder
for pose_name in os.listdir(dataset_path):
    pose_folder = os.path.join(dataset_path, pose_name)
    if not os.path.isdir(pose_folder):
        continue

    for img_name in os.listdir(pose_folder):
        img_path = os.path.join(pose_folder, img_name)
        img = cv2.imread(img_path)

        if img is None:
            continue

        results = pose_model(img)
        keypoints = results[0].keypoints.xy.cpu().numpy()

        if len(keypoints) > 0:
            flattened = keypoints[0].flatten()
            csv_rows.append(list(flattened) + [pose_name])

# Save to CSV
df = pd.DataFrame(csv_rows)
df.to_csv("yoga_poses.csv", index=False, header=False)
print("✅ yoga_poses.csv created with", len(csv_rows), "samples")