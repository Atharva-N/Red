import streamlit as st
import cv2
import numpy as np

img = st.camera_input("Take a photo")

if img:
    bytes_data = img.getvalue()
    arr = np.frombuffer(bytes_data, np.uint8)
    frame = cv2.imdecode(arr, cv2.IMREAD_COLOR)

    # Red filter
    frame[:, :, 0] = 0  # Blue
    frame[:, :, 1] = 0  # Green

    st.image(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
