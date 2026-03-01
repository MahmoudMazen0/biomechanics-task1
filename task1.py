"""
Biomechanics Task 1 - 2D Kinematic Motion Analysis using Sports2D
Video: Video1.mp4
"""

import sys, os, subprocess

# == Auto-switch to Python 3.11 where Sports2D is installed ==
PYTHON311 = r"C:\Users\mmmah\AppData\Local\Programs\Python\Python311\python.exe"
if os.path.exists(PYTHON311) and os.path.normcase(sys.executable) != os.path.normcase(PYTHON311):
    print(f"[INFO] Switching to Python 3.11...")
    result = subprocess.run([PYTHON311] + sys.argv)
    sys.exit(result.returncode)

from Sports2D.Sports2D import process

config_dict = {
    "base": {
        "video_input": ["zz.mp4"],
        "video_dir": "",
        "result_dir": "results",
        "nb_persons_to_detect": 1,
        "person_ordering_method": "highest_likelihood",
        "save_vid": True,
        "save_img": True,
        "save_pose": True,
        "save_angles": True,
        "calculate_angles": True,
        "show_realtime_results": True,
    },
    "pose": {
        "pose_model": "body_with_feet",
        "mode": "balanced",
        "det_frequency": 4,
        "device": "auto",
    },
    "angles": {
        "display_angle_values_on": ["body", "list"],
        "joint_angles": [
            "Right ankle", "Left ankle",
            "Right knee",  "Left knee",
            "Right hip",   "Left hip",
            "Right shoulder", "Left shoulder",
            "Right elbow", "Left elbow",
        ],
        "segment_angles": [
            "Right shank", "Left shank",
            "Right thigh", "Left thigh",
            "Pelvis", "Trunk",
            "Shoulders", "Head",
        ],
    },
    "post-processing": {
        "interpolate": True,
        "filter": True,
        "filter_type": "butterworth",
        "show_graphs": False,
        "save_graphs": True,
        "butterworth": {
            "order": 4,
            "cut_off_frequency": 6.0,
        },
    },
}

if __name__ == "__main__":
    print("=" * 60)
    print("  Biomechanics Task 1 - 2D Kinematic Analysis")
    print("  Video: Video1.mp4")
    print("  Powered by Sports2D v0.8.27")
    print("=" * 60)
    process(config_dict)
    print("\n" + "=" * 60)
    print("  Sports2D Analysis Complete!")
    print("  Results saved in: results/")
    print("  Now run: python analysis.py")
    print("=" * 60)