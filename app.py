import streamlit as st
from streamlit_webrtc import webrtc_streamer, VideoProcessorBase
import av
import numpy as np

st.title("🔴 Live Red Camera")

class RedFilter(VideoProcessorBase):
    def recv(self, frame):
        img = frame.to_ndarray(format="bgr24")

        # Keep only the red channel
        img[:, :, 0] = 0   # Blue
        img[:, :, 1] = 0   # Green

        return av.VideoFrame.from_ndarray(img, format="bgr24")

webrtc_streamer(
    key="red-camera",
    video_processor_factory=RedFilter,
    media_stream_constraints={
        "video": True,
        "audio": False,
    },
    rtc_configuration={
        "iceServers": [
            {"urls": ["stun:stun.l.google.com:19302"]}
        ]
    },
    async_processing=True,
)
