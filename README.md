# Biomechanics Task 1 — 2D Kinematic Motion Analysis

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Sports2D](https://img.shields.io/badge/Sports2D-pose_estimation-orange)
![License](https://img.shields.io/badge/License-MIT-green)

*Full 2D kinematic pipeline: pose estimation → quantitative computation → motion type classification*

</div>

---

## Overview

This project analyses human locomotion from a single monocular video using the [Sports2D](https://github.com/davidpagnon/Sports2D) library for markerless pose estimation, then computes and visualises all kinematic quantities required for Biomechanics Task 1.

| Script | What it does | Output |
|--------|-------------|--------|
| `task1.py` | Pose estimation — extracts joint positions and angles from `zz.mp4` | `results/zz_Sports2D/` |
| `analysis.py` | Computes all kinematics, classifies motion types, generates plots | `results/kinematic_plots/` |

---

## Results

### 📹 Analysed Video

`zz.mp4` — 41 frames · 30 FPS · 1.37 s · HALPE_26 skeleton model

### 📊 Generated Plots (9 figures)

| # | File | Content | Equation |
|---|------|---------|----------|
| 01 | `01_linear_displacement.png` | Δx, Δy, \|Δr\| vs time | **Δr = r(t) − r(t₀)** |
| 02 | `02_linear_velocity.png` | vx, vy, \|v\| vs time | **v = dr/dt** |
| 03 | `03_linear_acceleration.png` | ax, ay, \|a\| vs time | **a = dv/dt** |
| 04 | `04_angular_displacement.png` | Δθ vs time (8 joints) | **Δθ = θ(t) − θ(t₀)** |
| 05 | `05_angular_velocity.png` | ω vs time | **ω = dθ/dt** |
| 06 | `06_angular_acceleration.png` | α vs time | **α = dω/dt** |
| 07 | `07_segment_trajectory.png` | Full-body stick-figure motion trail | — |
| 08 | `08_motion_type_identification.png` | Global motion classification | — |
| 09 | `09_per_joint_motion_classification.png` | **Per-joint motion type table** | — |

### 📁 Additional Outputs

| File | Description |
|------|-------------|
| `results/summary_dashboard/00_summary_dashboard.png` | 4-panel overview dashboard |
| `results/summary_dashboard/quantitative_kinematic_report.csv` | All computed values (displacement, velocity, acceleration) |
| `results/summary_dashboard/kinematic_statistics.csv` | Min / Max / Mean per joint angle |

---

## Sample Outputs

### Segment Trajectory — Stick Figure Motion Trail
![Segment Trajectory](results/kinematic_plots/07_segment_trajectory.png)

### Per-Joint Motion Type Classification
![Per-Joint Classification](results/kinematic_plots/09_per_joint_motion_classification.png)

### Summary Dashboard
![Dashboard](results/summary_dashboard/00_summary_dashboard.png)

---

## Motion Type Classification (per joint)

| Joint | Rectilinear | Curvilinear | Angular | Rotational | Circular | Combined |
|-------|:-----------:|:-----------:|:-------:|:----------:|:--------:|:--------:|
| Hip (center) | | | | | ✅ | |
| Right Hip | | | ✅ | | ✅ | ✅ |
| Left Hip | | ✅ | ✅ | | | ✅ |
| Right Knee | | | ✅ | | ✅ | ✅ |
| Left Knee | | ✅ | ✅ | | | ✅ |
| Right Ankle | | | ✅ | | ✅ | ✅ |
| Left Ankle | | ✅ | ✅ | | | ✅ |
| Right Shoulder | | | ✅ | | ✅ | ✅ |
| Left Shoulder | | ✅ | ✅ | | | ✅ |
| Right Elbow | | | ✅ | | ✅ | ✅ |
| Left Elbow | | | ✅ | | ✅ | ✅ |

**Classification criteria:**

| Type | Criterion |
|------|-----------|
| Rectilinear | Y-range/X-range < 15 % (near-horizontal path) |
| Curvilinear | Both X and Y exhibit significant change |
| Circular | Median path curvature κ > 3 m⁻¹ |
| Angular | Joint angle range > 10° |
| Rotational | Net angle change > 180° (continuous spin) |
| Combined | Linear path **+** angular/rotational motion simultaneously |

---

## Calibration

Sports2D converts pixel → metre using:

| Parameter | Value | Source |
|-----------|-------|--------|
| Person height | 1.65 m | Manual input (default) |
| Camera distance | 10.00 m | Manual input (default) |
| Filter | Butterworth 4th order, 6 Hz | Configured in `task1.py` |
| Floor angle correction | 11.27° | Auto-detected from gait |

---

## Requirements

```
Python 3.11
sports2d
numpy
pandas
matplotlib
```

```bash
pip install sports2d numpy pandas matplotlib
```

---

## How to Run

```bash
# Step 1 — Pose estimation
python task1.py
# → writes results/zz_Sports2D/*.mot  (angles) and *.trc  (positions)

# Step 2 — Kinematic analysis
python analysis.py
# → writes results/kinematic_plots/  (9 plots) and summary CSV files
```

> Both scripts auto-relaunch under Python 3.11 if a different version is active.

---

## Numerical Methods

| Quantity | Method |
|----------|--------|
| Derivative | `numpy.gradient` (central finite differences) |
| Smoothing | 5-sample centred rolling mean |
| Angle fix | Normalise → `numpy.unwrap` → median-shift |
