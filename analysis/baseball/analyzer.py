"""Main baseball swing analyzer."""

import json
from typing import Any

import numpy as np

from analysis.common.body_model import (
    JOINT_NAMES,
    BodyRatio,
    select_body_data_index,
)
from analysis.baseball.bat_speed import calculate_bat_speed, calculate_impact_point
from analysis.baseball.gravity import calculate_center_of_gravity
from analysis.baseball.strike_zone import calculate_strike_zone_judgment


def load_skeleton_frames(input_json_path: str) -> list[dict]:
    """Load skeleton frames from JSON file.

    Expected format:
    {
        "frames": [
            {
                "frame_index": int,
                "coordinates": [
                    {"joint_name": str, "x": float, "y": float, "z": float},
                    ...
                ]
            },
            ...
        ]
    }
    """
    with open(input_json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    skeleton_frames = []
    for frame in data["frames"]:
        coords = {}
        for c in frame["coordinates"]:
            if c["joint_name"] in JOINT_NAMES:
                coords[c["joint_name"]] = (c["x"], c["y"], c["z"])
        skeleton_frames.append(coords)

    return skeleton_frames


def analyze_baseball_swing(
    input_json_path: str,
    user_height: float = 170.0,
    user_weight: float = 70.0,
    gender: str = "man",
    kaup_index: float = 1.88,
    verbose: bool = False,
) -> dict[str, Any]:
    """Analyze baseball swing from 3D pose data.

    Args:
        input_json_path: Path to JSON file with 3D skeleton data.
        user_height: User height in cm.
        user_weight: User weight in kg.
        gender: "man" or "woman".
        kaup_index: Kaup index for body data selection.
        verbose: Print debug information.

    Returns:
        Dictionary with analysis results:
        - idealgravity: Center of gravity per frame
        - judge: Strike zone judgment per frame
        - speed: Maximum bat speed (km/h)
        - speed_list: Bat speed per frame
        - speed_list_len: Number of speed measurements
        - max_speed_index: Frame index of max speed
    """
    skeleton_frames = load_skeleton_frames(input_json_path)
    total_frames = len(skeleton_frames)

    if verbose:
        print(f"[BaseballAnalyzer] Loaded {total_frames} frames")

    body_ratio = BodyRatio(skeleton_frames, user_height)
    ratio = body_ratio.calculate()

    data_idx = select_body_data_index(gender, kaup_index)

    impact_points = [
        calculate_impact_point(i, skeleton_frames, ratio)
        for i in range(total_frames)
    ]

    gravity_list = calculate_center_of_gravity(
        skeleton_frames, impact_points, data_idx, user_weight
    )

    judge_list = calculate_strike_zone_judgment(skeleton_frames, ratio)

    max_speed, speed_list, max_speed_idx = calculate_bat_speed(skeleton_frames, ratio)

    if verbose:
        print(f"User height={user_height}, ratio={ratio}")
        print(f"Max speed={max_speed:.2f} km/h at frame {max_speed_idx}")

    return {
        "idealgravity": gravity_list,
        "judge": judge_list,
        "speed": max_speed,
        "speed_list": speed_list,
        "speed_list_len": len(speed_list),
        "max_speed_index": max_speed_idx,
    }


# Backward compatibility alias
analyze_json = analyze_baseball_swing
