## 3D Point Cloud Sampling & Classification

A Python project for working with 3D point clouds (sampling and simple classification experiments). The repository contains helper scripts and a Jupyter notebook to explore and classify sampled 3D point clouds of different tree species.

This README explains the repository layout, how to run the code on Windows (PowerShell), suggested dependencies, data format, and next steps.

## Highlights
- Simple scripts for point cloud sampling and FPS (farthest point sampling).
- A Jupyter notebook `Classification_3d.ipynb` with experiments and visualizations.
- Example data under `sampled_data/` organized by species (e.g., `Buche/`, `Eiche/`, `Fichte/`, ...).

## Repository layout

- `3d_point.py` — helper utilities for 3D point operations (coordinate transforms, small helpers).
- `FPS_sampling.py` — script implementing FPS (farthest point sampling) for point clouds.
- `sampling.py` — other sampling helpers and utilities.
- `Classification_3d.ipynb` — notebook for exploring data, feature extraction and classification experiments.
- `sampled_data/` — folder with sampled .xyz point cloud files, grouped by species.

Typical data file names look like `102_fps.xyz` or `Bu1_fps.xyz` — these are ASCII point cloud files (x y z per line). Files with `_fps` were produced after FPS sampling.

## Minimal environment & dependencies

You can use a virtual environment. Example (PowerShell):

```powershell
# create and activate venv
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# install likely dependencies (adjust as needed)
pip install --upgrade pip
pip install numpy matplotlib pandas scikit-learn open3d
```

Note: This project does not include a pinned `requirements.txt` by default. Creating one is recommended. Suggested packages above are what the scripts/notebook commonly need; adapt if you use other libraries.

## Quickstart (PowerShell)

1. Open PowerShell and activate your virtual environment (see above).
2. To inspect a sampled file quickly (prints first few lines):

```powershell
Get-Content .\sampled_data\Buche\102_fps.xyz -TotalCount 10
```

3. To run a script (example: run FPS sampling script). Replace filenames/paths as needed.

```powershell
python FPS_sampling.py
```

4. To open the interactive notebook, launch Jupyter Lab/Notebook and open `Classification_3d.ipynb`:

```powershell
jupyter lab
# or
jupyter notebook
```

## Data format

- Each `.xyz` file is plain text with one point per line: `x y z` (space-separated). If extra columns exist (e.g., intensity or color), the notebook and scripts may need slight adjustments.
- Files named with `_fps` indicate they were produced with farthest point sampling; they typically contain a fixed number of points per sample.

## Suggestions & next steps

- Add a `requirements.txt` with pinned versions (I can generate a first draft if you'd like).
- Add small runnable CLI examples (e.g., `--input`, `--output`, `--npoints`) to scripts for easier automation.
- Add unit tests for sampling functions (simple tests to validate sizes and deterministic behavior given a seed).
- Add a small script to convert arbitrary `.ply` or `.pcd` files into the project's `.xyz` format.

## Files of interest (quick guide)

- `3d_point.py` — utilities; good place to centralize geometry helpers.
- `FPS_sampling.py` — core FPS implementation; add CLI flags to control input/output and number of samples.
- `sampling.py` — other sampling strategies/helpers.
- `Classification_3d.ipynb` — interactive analysis and model experiments.

## How you can help or contribute

- If you want, I can:
  - generate a `requirements.txt` (I recommend this as a next change),
  - add CLI flags to `FPS_sampling.py` and `sampling.py`,
  - create a small test harness to validate sampling output.

If you'd like any of the above, tell me which and I'll implement them.

---

Last updated: 2025-11-24
