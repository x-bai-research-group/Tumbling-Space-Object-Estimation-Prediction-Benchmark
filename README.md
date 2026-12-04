# Tumbling Space Object Estimation and Prediction Benchmark

## Overview

This repository provides a benchmark dataset for the development and evaluation of stereo-vision-based methods for estimating and predicting the motion and physical properties of tumbling space objects.

The dataset combines simulated stereo image sequences generated using a virtual Blender scene and experimental stereo image sequences acquired at the Testbed for Autonomous Space Proximity and Rendezvous Operations (TASPRO) facility. It also includes corresponding rigid-body motion data, target inertia parameters, and stereo camera calibration parameters.

The dataset is intended to support research in:
- Stereo-vision-based 3D reconstruction of tumbling space objects.
- Attitude and angular velocity estimation.
- Inertia parameter estimation.
- Rigid-body motion estimation and prediction.

## Dataset contents

The dataset consists of stereo image sequences of a tumbling space-object model captured using a ZED 2i stereo camera and generated using a virtual Blender scene, along with the corresponding rigid-body motion and camera calibration data.

The repository includes the following data:

- **Images:** Contains two subdirectories, `Blender` and `TASPRO`, corresponding to the simulated and experimental image datasets, respectively.
    - `Blender`: Contains synchronized and rectified left and right camera images rendered from the virtual Blender scene of the tumbling target.
    - `TASPRO`: Contains synchronized left and right camera images acquired using a ZED 2i stereo camera at the TASPRO experimental facility.
- **`data_tumbling_motion.npz`:** Contains the target's inertia parameters, initial conditions, ground-truth angular velocities and attitudes, and the attitudes achieved by the UR3e robotic manipulator.
- **`data_camera_parameters.npz`:** Contains the intrinsic and extrinsic calibration parameters of the stereo camera system, as well as the pose of the camera relative to the inertial frame.
- **`load_data.py`:** Python script for loading and accessing the dataset files (`data_tumbling_motion.npz` and `data_camera_parameters.npz`).

The dataset is intended to support the development and evaluation of methods for stereo-vision-based attitude, angular velocity, and inertia parameter estimation and 3D reconstruction of tumbling space objects.

## Reference frame definitions

The following reference frames are used throughout the dataset:

| Frame | Description                                                                                                             |
|:------|:------------------------------------------------------------------------------------------------------------------------|
| `I`   | Arbitrary inertial frame (UR3e base frame in the experiment)                                                            |
| `B`   | Principal axes body frame of the target, located at its center of mass (UR3e Tool Center Point frame in the experiment) |
| `Cm`  | Camera frame of the left stereo camera, located at its center of projection                                             |

## Dataset Variables

The repository provides two `.npz` files containing the tumbling motion data and stereo camera parameters.

### 1. `data_tumbling_motion.npz`

This file contains the rigid-body inertia parameters, initial conditions, ground-truth tumbling motion, and the attitude data achieved by the UR3e robotic manipulator.

| Variable        | Description                                                                                                                       | Unit  |
|:----------------|:----------------------------------------------------------------------------------------------------------------------------------|:------|
| `I_trg`         | Diagonal inertia tensor in principal axes coordinates, parameterized by inertia ratios                                            |       |
| `k1`            | First logarithmic inertia ratio, \( \ln(I_1/I_2) \)                                                                               |       |
| `k2`            | Second logarithmic inertia ratio, \( \ln(I_2/I_3) \)                                                                              |       |
| `w_BI_B_init`   | Initial angular velocity of B relative to I, expressed in B                                                                       | rad/s |
| `q_B__I_init`   | Initial attitude quaternion of B relative to I                                                                                    |       |
| `n_tStep_est`   | Number of time steps in the estimation window                                                                                     |       |
| `tSpan_est`     | Time instances within the estimation window                                                                                       | s     |
| `rho_0_I_truth` | True position of B relative to I, expressed in I                                                                                  | m     |
| `w_BI_B_truth`  | Ground-truth angular velocity vectors of B relative to I, expressed in B, at the respective time instances                        | rad/s |
| `q_B__I_truth`  | Ground-truth attitude quaternions of B relative to I at the respective time instances                                             |       |
| `C_B__I_truth`  | Corresponding ground-truth direction cosine matrices (DCMs) of B relative to I                                                    |       |
| `rho_0_I_ur`    | Position of B (UR3e TCP frame) relative to I (UR3e base frame), expressed in I, achieved by UR3e at the respective time instances | m     |
| `q_B__I_ur`     | Attitude quaternions of B (UR3e TCP frame) relative to I (UR3e base frame), achieved by UR3e at the respective time instances     |       |
| `C_B__I_ur`     | Corresponding DCMs of the UR3e-achieved attitude quaternions                                                                      |       |

### 2. `data_camera_parameters.npz`

This file contains the intrinsic and extrinsic calibration parameters of the stereo camera system, along with the camera pose relative to the inertial frame.

| Variable | Description                                                                                                                | Unit    |
|:---|:---------------------------------------------------------------------------------------------------------------------------|:--------|
| `K_left` | Intrinsic matrix of the left camera                                                                                        | pixel   |
| `K_right` | Intrinsic matrix of the right camera                                                                                       | pixel   |
| `R` | DCM of the right camera frame relative to the left camera frame                                                            |
| `T` | Position of the right camera optical center relative to the left camera optical center, expressed in the left camera frame | m       |
| `cx_L` | Horizontal coordinate of the left camera's principal point, measured from the top-left image corner                        | pixel   |
| `cy_L` | Vertical coordinate of the left camera's principal point, measured from the top-left image corner                          | pixel   |
| `cx_R` | Horizontal coordinate of the right camera's principal point, measured from the top-left image corner                       | pixel   |
| `cy_R` | Vertical coordinate of the right camera's principal point, measured from the top-left image corner                         | pixel   |
| `image_width` | Image width                                                                                                                | pixel   |
| `image_height` | Image height                                                                                                               | pixel   |
| `pixel_size` | Physical pixel size                                                                                                        | m/pixel |
| `f_px` | Focal length                                                                                                               | pixel   |
| `f_m` | Focal length                                                                                                               | m       |
| `b` | Stereo camera baseline                                                                                                     | m       |
| `p_CmI_I` | Position of the camera frame origin relative to the inertial frame origin, expressed in I                                  | m       |
| `C_Cm__I` | DCM of the camera frame relative to the inertial frame                                                                     |         |
| `q_Cm__I` | Attitude quaternion of the camera frame relative to the inertial frame                                                     |         |


## Installation and usage

### 1. Clone the complete repository

To clone the entire repository, including the image datasets, data files, and Python loading script, run:

```bash
git clone https://github.com/x-bai-research-group/Tumbling-Space-Object-Estimation-Prediction-Benchmark.git
cd Tumbling-Space-Object-Estimation-Prediction-Benchmark
```


### 2. Clone individual datasets or files

If you only need specific components of the repository, you can use Git sparse checkout to retrieve the required content without checking out the entire repository.

First, initialize a sparse checkout:

```bash
git clone --filter=blob:none --sparse https://github.com/x-bai-research-group/Tumbling-Space-Object-Estimation-Prediction-Benchmark.git
cd Tumbling-Space-Object-Estimation-Prediction-Benchmark
```

By default, the root-level files are checked out, including `data_tumbling_motion.npz`, `data_camera_parameters.npz`, `load_data.py`, and `README.md`. The image datasets are not checked out by default.

To retrieve a specific image dataset, use:

**Blender image dataset:**
```bash
git sparse-checkout add images/Blender
```

**TASPRO experimental image dataset:**
```bash
git sparse-checkout add images/TASPRO
```

To retrieve both image datasets:

```bash
git sparse-checkout add images/Blender images/TASPRO
```

[//]: # (If you only need specific root-level files instead of the default root-level contents, use non-cone mode. For example, to retrieve only the README and tumbling motion data:)

[//]: # ()
[//]: # (```bash)

[//]: # (git sparse-checkout set --no-cone -- README.md data_tumbling_motion.npz)

[//]: # (```)

[//]: # ()
[//]: # (Replace the paths with the files or directories you wish to retrieve.)

### 3. Requirements

The `load_data.py` script requires Python 3 and NumPy.

Install NumPy using:

```bash
pip install numpy
```

No additional Python packages are required to run the loading script.

### 4. Run the data loading script

After cloning the complete repository or downloading the required files, navigate to the repository directory and run:

```bash
python load_data.py
```

The script loads the dataset files:

- `data_tumbling_motion.npz`
- `data_camera_parameters.npz`

Make sure that `load_data.py`, `data_tumbling_motion.npz`, and `data_camera_parameters.npz` are located in the same directory. 
If the dataset files are stored in a different directory, modify the file paths in load_data.py accordingly.

## Citation

If you use this dataset in your research, please cite this repository:

```bibtex
@misc{tumbling_space_object_benchmark,
    author = {Kabir, Rabiul Hasan and Bai, Xiaoli},
    title = {Tumbling Space Object Estimation and Prediction Benchmark},
    year = {2026},
    howpublished = {\url{https://github.com/x-bai-research-group/Tumbling-Space-Object-Estimation-Prediction-Benchmark}},
    note = {Research dataset}
}
