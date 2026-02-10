"""Center of gravity analysis for baseball swing."""

import numpy as np
from analysis.common.body_model import CENTER_OF_GRAVITY_DATA


def calculate_segment_cog(
    data_idx: int,
    impact_point: np.ndarray,
    weight: float,
    frame_num: int,
    skeleton_frames: list[dict],
) -> list[list[float]]:
    """Calculate segment-wise center of gravity for a single frame.

    Returns list of [x, y, z] for each body segment plus impact point and total COG.
    """
    data_block = CENTER_OF_GRAVITY_DATA[data_idx]["data"]
    default_block = CENTER_OF_GRAVITY_DATA[0]["data"]
    frame = skeleton_frames[frame_num]

    hip = np.array(frame["Hip"])
    r_hip = np.array(frame["RHip"])
    r_knee = np.array(frame["RKnee"])
    r_ankle = np.array(frame["RAnkle"])
    l_hip = np.array(frame["LHip"])
    l_knee = np.array(frame["LKnee"])
    l_ankle = np.array(frame["LAnkle"])
    spine = np.array(frame["Spine"])
    thorax = np.array(frame["Thorax"])
    neck = np.array(frame["Neck/Nose"])
    head_pos = np.array(frame["Head"])
    l_shoulder = np.array(frame["LShoulder"])
    l_elbow = np.array(frame["LElbow"])
    l_wrist = np.array(frame["LWrist"])
    r_shoulder = np.array(frame["RShoulder"])
    r_elbow = np.array(frame["RElbow"])
    r_wrist = np.array(frame["RWrist"])

    cog_ratio = data_block["cog_ratio"]
    default_cog = default_block["cog_ratio"]
    mass_ratio = data_block["mass_ratio"]

    head = (1 - cog_ratio[0] / 100) * head_pos + default_cog[0] / 100 * neck
    body = (1 - cog_ratio[1] / 100) * thorax + default_cog[1] / 100 * hip
    l_uparm = (1 - cog_ratio[2] / 100) * l_shoulder + default_cog[2] / 100 * l_elbow
    r_uparm = (1 - cog_ratio[2] / 100) * r_shoulder + default_cog[2] / 100 * r_elbow
    l_forearm = (1 - cog_ratio[3] / 100) * l_elbow + default_cog[3] / 100 * l_wrist
    r_forearm = (1 - cog_ratio[3] / 100) * r_elbow + default_cog[3] / 100 * r_wrist
    l_hand = l_wrist
    r_hand = r_wrist
    l_thigh = (1 - cog_ratio[5] / 100) * l_hip + default_cog[5] / 100 * l_knee
    r_thigh = (1 - cog_ratio[5] / 100) * r_hip + default_cog[5] / 100 * r_knee
    l_shank = (1 - cog_ratio[6] / 100) * l_knee + default_cog[6] / 100 * l_ankle
    r_shank = (1 - cog_ratio[6] / 100) * r_knee + default_cog[6] / 100 * r_ankle
    l_foot = l_ankle
    r_foot = r_ankle

    bat_impact = (1 - 1 / 3) * impact_point + (1 / 3) * r_wrist

    cog = (
        (mass_ratio[0] / 100) * head
        + (mass_ratio[1] / 100) * body
        + (mass_ratio[2] / 100) * l_uparm
        + (mass_ratio[2] / 100) * r_uparm
        + (mass_ratio[3] / 100) * l_forearm
        + (mass_ratio[3] / 100) * r_forearm
        + (mass_ratio[4] / 100) * l_hand
        + (mass_ratio[4] / 100) * r_hand
        + (mass_ratio[5] / 100) * l_thigh
        + (mass_ratio[5] / 100) * r_thigh
        + (mass_ratio[6] / 100) * l_shank
        + (mass_ratio[6] / 100) * r_shank
        + (mass_ratio[7] / 100) * l_foot
        + (mass_ratio[7] / 100) * r_foot
    ) * weight + 0.9 * bat_impact
    cog = cog / (weight + 0.9)

    return [
        head.tolist(),
        body.tolist(),
        l_uparm.tolist(),
        r_uparm.tolist(),
        l_forearm.tolist(),
        r_forearm.tolist(),
        l_hand.tolist(),
        r_hand.tolist(),
        l_thigh.tolist(),
        r_thigh.tolist(),
        l_shank.tolist(),
        r_shank.tolist(),
        l_foot.tolist(),
        r_foot.tolist(),
        bat_impact.tolist(),
        cog.tolist(),
    ]


def calculate_center_of_gravity(
    skeleton_frames: list[dict],
    impact_points: list[np.ndarray],
    data_idx: int = 0,
    weight: float = 70.0,
) -> list[list[float]]:
    """Calculate center of gravity for all frames.

    Args:
        skeleton_frames: List of frame dicts with joint positions.
        impact_points: List of impact point positions for each frame.
        data_idx: Body data index from select_body_data_index.
        weight: Body weight in kg.

    Returns:
        List of [x, y, z] center of gravity for each frame.
    """
    gravity_list = []
    for i in range(len(skeleton_frames)):
        segments = calculate_segment_cog(
            data_idx, impact_points[i], weight, i, skeleton_frames
        )
        gravity_list.append(segments[15])  # Total body COG
    return gravity_list
