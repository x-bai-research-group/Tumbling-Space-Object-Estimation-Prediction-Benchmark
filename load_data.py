import numpy as np


# Load tumbling motion data
data_tumbling_motion = np.load('data_tumbling_motion.npz')

# Rigid-body inertia parameters
I_trg = data_tumbling_motion['I_trg']  # Diagonal inertia tensor in principal axes coordinates, parameterized by inertia parameter ratios
k1 = data_tumbling_motion['k1']  # First logarithmic inertia parameter ratio: ln(I1/I2)
k2 = data_tumbling_motion['k2']  # Second logarithmic inertia parameter ratio: ln(I2/I3)

# Initial conditions
w_BI_B_init = data_tumbling_motion['w_BI_B_init']  # Initial angular velocity of B relative to I, expressed in B (rad/s)
q_B__I_init = data_tumbling_motion['q_B__I_init']  # Initial attitude quaternion of B relative to I

# Estimation window
n_tStep_est = data_tumbling_motion['n_tStep_est']  # Number of time steps in the estimation window
tSpan_est = data_tumbling_motion['tSpan_est']  # Time instances within the estimation window (s)

# Ground-truth tumbling motion
rho_0_I_truth = data_tumbling_motion['rho_0_I_truth'] # True position of B relative to I (m)
w_BI_B_truth = data_tumbling_motion['w_BI_B_truth']  # True angular velocity vectors of B relative to I, expressed in B, at the respective time instances (rad/s)
q_B__I_truth = data_tumbling_motion['q_B__I_truth']  # True attitude quaternions of B relative to I at the respective time instances
C_B__I_truth = data_tumbling_motion['C_B__I_truth']  # True corresponding direction cosine matrices (DCMs) of B relative to I

# UR3e-reached motion
rho_0_I_ur = data_tumbling_motion['rho_0_I_ur']  # Position of B (UR3e TCP frame) relative to I (UR3e base frame), achieved by UR3e at the respective time instances (m)
q_B__I_ur = data_tumbling_motion['q_B__I_ur']  # Attitude quaternions of B (UR3e TCP frame) relative to I (UR3e base frame), achieved by UR3e at the respective time instances
C_B__I_ur = data_tumbling_motion['C_B__I_ur']  # Corresponding DCMs of B relative to I


# Load stereo camera parameters
data_cam_param = np.load('data_camera_parameters.npz')

# Camera intrinsic parameters
K_left = data_cam_param['K_left']  # Intrinsic matrix of the left camera (pixel)
K_right = data_cam_param['K_right']  # Intrinsic matrix of the right camera (pixel)

cx_L = data_cam_param['cx_L']  # Horizontal coordinate of the left camera's principal point, measured from the top-left image corner (pixel)
cy_L = data_cam_param['cy_L']  # Vertical coordinate of the left camera's principal point, measured from the top-left image corner (pixel)
cx_R = data_cam_param['cx_R']  # Horizontal coordinate of the right camera's principal point, measured from the top-left image corner (pixel)
cy_R = data_cam_param['cy_R']  # Vertical coordinate of the right camera's principal point, measured from the top-left image corner (pixel)

image_width = data_cam_param['image_width']  # Image width (pixel)
image_height = data_cam_param['image_height']  # Image height (pixel)
pixel_size = data_cam_param['pixel_size']  # Physical pixel size (m/pixel)

f_px = data_cam_param['f_px']  # Focal length (pixel)
f_m = data_cam_param['f_m']  # Focal length (m)

# Stereo extrinsic parameters
R = data_cam_param['R']  # DCM of the right camera frame relative to the left camera frame
T = data_cam_param['T']  # Position of the right camera optical center relative to the left camera optical center, expressed in the left camera frame C (m)
b = data_cam_param['b']  # Stereo camera baseline (m)

# Camera pose relative to the inertial frame
p_CmI_I = data_cam_param['p_CmI_I']  # Position of the camera frame origin relative to the inertial frame origin, expressed in I (m)
C_Cm__I = data_cam_param['C_Cm__I']  # DCM of the camera frame relative to the inertial frame
q_Cm__I = data_cam_param['q_Cm__I']  # Attitude quaternion of the camera frame relative to the inertial frame