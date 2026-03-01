# Biomechanics Task 1 – 2D Kinematic Motion Analysis

A Python pipeline that performs full **2D kinematic analysis** of human movement video using [Sports2D](https://github.com/davidpagnon/Sports2D), then computes and visualises all required kinematic quantities.

---

## What it does

| Step | Script | Output |
|------|--------|--------|
| 1. Pose estimation + angle extraction | `task1.py` | `results/zz_Sports2D/` (`.mot`, `.trc`) |
| 2. Kinematic analysis & plotting | `analysis.py` | `results/kinematic_plots/` (11 plots + CSV) |

### Generated Plots

| File | Content |
|------|---------|
| `01_linear_displacement.png` | Δx, Δy, \|Δr\| vs time – 4 key markers |
| `02_linear_velocity.png` | vx, vy, \|v\| vs time |
| `03_linear_acceleration.png` | ax, ay, \|a\| vs time |
| `04_angular_displacement.png` | Δθ vs time per joint |
| `05_angular_velocity.png` | ω vs time per joint |
| `06_angular_acceleration.png` | α vs time per joint |
| `07_segment_trajectory.png` | Stick-figure motion trail |
| `08_motion_type_identification.png` | Global motion classification |
| `09_per_joint_motion_classification.png` | **Per-joint motion type table + XY paths** |
| `summary_dashboard/00_summary_dashboard.png` | 4-panel overview |
| `summary_dashboard/quantitative_kinematic_report.csv` | All numeric values |

### Mathematical equations used

| Quantity | Equation |
|----------|----------|
| Linear displacement | Δr = r(t) – r(t₀) |
| Linear velocity | v = dr/dt |
| Linear acceleration | a = dv/dt |
| Angular displacement | Δθ = θ(t) – θ(t₀) |
| Angular velocity | ω = dθ/dt |
| Angular acceleration | α = dω/dt |

Numerical derivatives use `numpy.gradient` (central differences). Signals are pre-smoothed with a 5-sample rolling mean.

---

## Requirements

```
Python 3.11
Sports2D
numpy
pandas
matplotlib
```

Install:
```bash
pip install sports2d numpy pandas matplotlib
```

---

## How to run

```bash
# 1 – Pose estimation
python task1.py          # produces results/zz_Sports2D/*.mot and *.trc

# 2 – Kinematic analysis
python analysis.py       # produces results/kinematic_plots/*.png + CSV
```

> The scripts auto-relaunch themselves under Python 3.11 if a different version is detected.

---

## Calibration notes

Sports2D converts pixel coordinates to metres using:
- **Person height** (default 1.65 m) — set `first_person_height` in `task1.py`
- **Camera distance** (default 10 m) — set `perspective_value` in `task1.py`
- **Butterworth filter**: 4th order, 6 Hz cut-off

---

## Sample outputs

### Segment Trajectory
![Segment Trajectory](results/kinematic_plots/07_segment_trajectory.png)

### Per-Joint Motion Classification
![Per-Joint Classification](results/kinematic_plots/09_per_joint_motion_classification.png)

### Summary Dashboard
![Summary Dashboard](results/summary_dashboard/00_summary_dashboard.png)
