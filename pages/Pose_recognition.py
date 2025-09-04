import streamlit as st
import cv2
import numpy as np
from ultralytics import YOLO
import joblib
import pandas as pd

st.markdown(
    f"""
    <style>
    .stApp {{
        background-image: url("https://t4.ftcdn.net/jpg/03/98/17/39/360_F_398173959_bFbdapwjW7uahAeYtVe7dD5RLJtvuVGM.jpg");
        background-size: cover;
    }}
    </style>
    """,
    unsafe_allow_html=True
)

# ----------------------------
# Load trained models
# ----------------------------
pose_model = YOLO("yolov8n-pose.pt")   # YOLOv8 pose model
clf = joblib.load("yoga_pose_model.pkl")  # Your trained classifier

# ----------------------------
# Helper function to extract keypoints
# ----------------------------
def extract_keypoints(results):
    keypoints = results[0].keypoints.xy.cpu().numpy()  # shape: (1, 17, 2)
    if len(keypoints) > 0:
        return keypoints[0].flatten()  # Flatten to 1D vector
    return None

# ----------------------------
# Streamlit App
# ----------------------------
st.title("🧘 Yoga Pose Recognition")
st.write("Use your webcam to capture a yoga pose and recognize it.")

# Webcam input
img_file = st.camera_input("Take a photo")

if img_file:
    # Convert image to numpy array
    file_bytes = np.asarray(bytearray(img_file.read()), dtype=np.uint8)
    frame = cv2.imdecode(file_bytes, 1)

    # Run pose detection
    results = pose_model(frame)

    # Extract keypoints
    keypoints = extract_keypoints(results)

    if keypoints is not None:
        # Prepare DataFrame for classifier
        df = pd.DataFrame([keypoints])

        # Predict pose
        predicted_pose = clf.predict(df)[0]
        st.success(f"✅ Recognized Yoga Pose: *{predicted_pose}*")
    else:
        st.warning("⚠ No keypoints detected. Try again.")

    # Show annotated image
    annotated_frame = results[0].plot()
    st.image(annotated_frame, caption="Pose Detection", use_container_width=True)

