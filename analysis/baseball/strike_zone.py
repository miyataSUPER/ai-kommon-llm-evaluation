"""Strike zone analysis for baseball swing."""

import numpy as np
import matplotlib.path as mpath

from analysis.baseball.bat_speed import calculate_impact_point


def define_strike_zone(
    skeleton_frames: list[dict],
    ratio: float,
) -> list[float]:
    """Define strike zone boundaries based on first frame skeleton.

    Args:
        skeleton_frames: List of frame dicts with joint positions.
        ratio: Body scale ratio.

    Returns:
        Zone as [minX, minY, minZ, maxX, maxY, maxZ].
    """
    frame = skeleton_frames[0]
    l_shoulder_z = frame["LShoulder"][2]
    hip_z = frame["Hip"][2]
    knee_z = frame["LKnee"][2]

    min_x = -21.6 * ratio
    max_x = 21.6 * ratio
    min_y = 76.15 * ratio
    max_y = 119.35 * ratio
    min_z = knee_z
    max_z = (l_shoulder_z + hip_z) / 2

    return [min_x, min_y, min_z, max_x, max_y, max_z]


def is_in_strike_zone(
    point: np.ndarray,
    zone: list[float],
) -> bool:
    """Check if a point is inside the strike zone.

    The strike zone is modeled as a pentagonal prism.

    Args:
        point: Point position [x, y, z].
        zone: Zone boundaries [minX, minY, minZ, maxX, maxY, maxZ].

    Returns:
        True if point is inside the zone.
    """
    x, y, z = point
    min_x, min_y, min_z, max_x, max_y, max_z = zone

    if not (min_z <= z <= max_z):
        return False

    vertices = [
        np.array([max_x, max_y]),
        np.array([max_x, min_y]),
        np.array([0, max_y]),
        np.array([0, min_y]),
        np.array([min_x, (max_y + min_y) / 2]),
    ]
    path = mpath.Path(vertices)
    return path.contains_point((x, y))


def calculate_strike_zone_judgment(
    skeleton_frames: list[dict],
    ratio: float,
) -> list[bool]:
    """Calculate whether bat is in strike zone for each frame.

    Args:
        skeleton_frames: List of frame dicts with joint positions.
        ratio: Body scale ratio.

    Returns:
        List of boolean values indicating strike zone hit per frame.
    """
    zone = define_strike_zone(skeleton_frames, ratio)
    judgments = []

    for i in range(len(skeleton_frames)):
        impact_point = calculate_impact_point(i, skeleton_frames, ratio)
        is_inside = is_in_strike_zone(impact_point, zone)
        judgments.append(is_inside)

    return judgments
