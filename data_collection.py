import streamlit as st
import cv2
import numpy as np
import pandas as pd
from ultralytics import YOLO
import os

# Load YOLOv8 pose model
pose_model = YOLO("yolov8n-pose.pt")

st.title("📸 Yoga Pose Data Collector")
st.write("Capture a yoga pose, label it, and save it to your dataset.")

# Webcam input
img_file = st.camera_input("Take a photo")

if img_file:
    # Convert image to numpy array
    file_bytes = np.asarray(bytearray(img_file.read()), dtype=np.uint8)
    frame = cv2.imdecode(file_bytes, 1)

    # Run pose detection
    results = pose_model(frame)
    keypoints = results[0].keypoints.xy.cpu().numpy()

    if len(keypoints) > 0:
        flattened = keypoints[0].flatten()
        pose_label = st.text_input("Enter the name of this yoga pose")

        if st.button("Save pose to CSV") and pose_label:
            # Create DataFrame row
            row = pd.DataFrame([list(flattened) + [pose_label]])

            # Check if file exists
            file_exists = os.path.isfile("yoga_poses.csv")

            # Save to CSV
            row.to_csv("yoga_poses.csv", mode="a", header=not file_exists, index=False)
            st.success(f"✅ Saved pose: {pose_label}")
    else:
        st.warning("⚠ No keypoints detected. Try again.")
