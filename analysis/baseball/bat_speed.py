"""Bat speed analysis for baseball swing."""

import numpy as np
from pyquaternion import Quaternion


def calculate_impact_point(
    frame_idx: int,
    skeleton_frames: list[dict],
    ratio: float,
) -> np.ndarray:
    """Calculate bat impact point from wrist and elbow positions.

    Args:
        frame_idx: Frame index.
        skeleton_frames: List of frame dicts with joint positions.
        ratio: Body scale ratio.

    Returns:
        Impact point position as numpy array [x, y, z].
    """
    frame = skeleton_frames[frame_idx]
    r_wrist = np.array(frame["RWrist"])
    r_elbow = np.array(frame["RElbow"])

    direction = r_wrist - r_elbow
    norm = np.linalg.norm(direction)
    if norm < 1e-6:
        return r_wrist

    direction_unit = direction / norm
    up = np.array([0, 1, 0])
    perp = np.cross(direction_unit, up)
    if np.linalg.norm(perp) < 1e-6:
        up = np.array([1, 0, 0])
        perp = np.cross(direction_unit, up)
    perp = perp / np.linalg.norm(perp)

    rotation_axis = np.cross(perp, direction_unit)
    rotation_axis = rotation_axis / np.linalg.norm(rotation_axis)

    q = Quaternion(axis=rotation_axis, angle=np.pi / 2)
    offset = np.array([0, 70 * ratio, 0])
    rotated = q.rotate(offset)

    return r_wrist + rotated


def calculate_bat_speed(
    skeleton_frames: list[dict],
    ratio: float,
    fps: float = 30.0,
) -> tuple[float, list[float], int]:
    """Calculate bat speed for all frames.

    Args:
        skeleton_frames: List of frame dicts with joint positions.
        ratio: Body scale ratio.
        fps: Frames per second (default 30).

    Returns:
        Tuple of (max_speed, speed_list, max_speed_frame_index).
        Speed is in km/h.
    """
    dt = 1.0 / fps
    speed_list = []

    for i in range(len(skeleton_frames) - 1):
        p_now = calculate_impact_point(i, skeleton_frames, ratio)
        if p_now[1] > 0:
            p_next = calculate_impact_point(i + 1, skeleton_frames, ratio)
            velocity = (p_next - p_now) / ratio / dt
            speed = np.linalg.norm(velocity)
            speed_kmh = speed / 100000 * 3600
            speed_list.append(speed_kmh)
        else:
            speed_list.append(0.0)

    if not speed_list:
        return 0.0, [], 0

    max_speed = max(speed_list)
    max_idx = speed_list.index(max_speed)
    return max_speed, speed_list, max_idx
