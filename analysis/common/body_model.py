"""Body model utilities for motion analysis."""

import numpy as np

JOINT_NAMES = [
    "Hip", "RHip", "RKnee", "RAnkle",
    "LHip", "LKnee", "LAnkle",
    "Spine", "Thorax", "Neck/Nose", "Head",
    "LShoulder", "LElbow", "LWrist",
    "RShoulder", "RElbow", "RWrist"
]

CENTER_OF_GRAVITY_DATA = [
    {
        "group": "Group 13 (N=11)",
        "data": {
            "parts": ["head", "trunk", "upper_arm", "forearm", "hand", "thigh", "shank", "foot"],
            "mass_ratio": [9.5, 46.2, 2.3, 1.4, 0.9, 10.6, 5, 2],
            "cog_ratio": [75.6, 50.5, 52.6, 42.4, 84.4, 48.1, 41.3, 54.9],
        },
    },
    {
        "group": "Group 14 (N=16)",
        "data": {
            "parts": ["head", "trunk", "upper_arm", "forearm", "hand", "thigh", "shank", "foot"],
            "mass_ratio": [8.4, 46.8, 2.4, 1.5, 0.9, 10.7, 5.1, 1.9],
            "cog_ratio": [77.6, 50.3, 53.4, 42, 83.3, 48.5, 41.3, 53.6],
        },
    },
    {
        "group": "Group 15 (N=10)",
        "data": {
            "parts": ["head", "trunk", "upper_arm", "forearm", "hand", "thigh", "shank", "foot"],
            "mass_ratio": [8.6, 47.2, 2.4, 1.6, 0.8, 10.9, 4.9, 1.6],
            "cog_ratio": [76.3, 50.8, 53.3, 40.8, 84.2, 47.1, 41.7, 54.8],
        },
    },
    {
        "group": "Group 16 (N=11)",
        "data": {
            "parts": ["head", "trunk", "upper_arm", "forearm", "hand", "thigh", "shank", "foot"],
            "mass_ratio": [9.4, 46, 2.3, 1.4, 0.9, 11.2, 4.7, 1.8],
            "cog_ratio": [77, 51.2, 52, 41.3, 88.5, 47.4, 41, 53.3],
        },
    },
    {
        "group": "Group 17 (N=15)",
        "data": {
            "parts": ["head", "trunk", "upper_arm", "forearm", "hand", "thigh", "shank", "foot"],
            "mass_ratio": [8.4, 45.2, 2.3, 1.5, 0.8, 11.6, 5.3, 1.6],
            "cog_ratio": [77.5, 50.6, 52.5, 41, 79.3, 46.4, 40.2, 54.6],
        },
    },
    {
        "group": "Group 18 (N=7)",
        "data": {
            "parts": ["head", "trunk", "upper_arm", "forearm", "hand", "thigh", "shank", "foot"],
            "mass_ratio": [7.8, 47.2, 2.5, 1.3, 0.7, 11.6, 4.8, 1.6],
            "cog_ratio": [79, 51.3, 54.2, 41.5, 82.2, 47, 40.5, 54.5],
        },
    },
]


class BodyRatio:
    """Calculate body ratio from skeleton frames and user height."""

    def __init__(self, skeleton_frames: list[dict], user_height: float):
        self.skeleton_frames = skeleton_frames
        self.user_height = user_height

    def calculate(self) -> float:
        """Calculate scale ratio from first frame skeleton to user height."""
        frame = self.skeleton_frames[0]
        head = np.array(frame["Head"])
        thorax = np.array(frame["Thorax"])
        spine = np.array(frame["Spine"])
        hip = np.array(frame["Hip"])
        rhip = np.array(frame["RHip"])
        rknee = np.array(frame["RKnee"])
        rankle = np.array(frame["RAnkle"])

        total_length = (
            np.linalg.norm(head - thorax)
            + np.linalg.norm(thorax - spine)
            + np.linalg.norm(spine - hip)
            + np.linalg.norm(rhip - rknee)
            + np.linalg.norm(rknee - rankle)
        )

        if abs(self.user_height) < 1e-6:
            return 1.0
        return total_length / self.user_height


def select_body_data_index(gender: str, kaup_index: float) -> int:
    """Select appropriate body data index based on gender and Kaup index."""
    if gender == "man":
        if kaup_index <= 1.767:
            return 0
        elif kaup_index < 1.979:
            return 1
        else:
            return 2
    else:
        if kaup_index <= 1.757:
            return 3
        elif kaup_index < 2.031:
            return 4
        else:
            return 5
