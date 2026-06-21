import streamlit as st
from streamlit_webrtc import webrtc_streamer, VideoProcessorBase
import av
import cv2
import numpy as np

st.title("Live Red Filter Camera")

class RedFilter(VideoProcessorBase):
    def recv(self, frame):

        img = frame.to_ndarray(format="bgr24")

        filtered = img.copy()

        # Your filter logic
        filtered[:, :, 1] = (filtered[:, :, 1] * 0.3).astype(np.uint8)

        return av.VideoFrame.from_ndarray(filtered, format="bgr24")

webrtc_streamer(
    key="red-filter",
    video_processor_factory=RedFilter,
    media_stream_constraints={
        "video": True,
        "audio": False
    }
)