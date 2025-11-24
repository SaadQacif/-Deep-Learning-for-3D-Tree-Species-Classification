import open3d as o3d
import numpy as np
import random

# === PARAMÈTRES ===
file_path = "data_/Buche/3.pts"  # 🔁 Change ce chemin vers un de tes fichiers
uniform_ratio = 0.1
fps_nb_points = 1024
voxel_size = 0.05

# === CHARGEMENT ===
def load_point_cloud(file_path):
    points = np.loadtxt(file_path, usecols=(0, 1, 2))
    pcd = o3d.geometry.PointCloud()
    pcd.points = o3d.utility.Vector3dVector(points)
    return pcd

# === FPS (Farthest Point Sampling) ===
def farthest_point_sampling(pcd, k):
    points = np.asarray(pcd.points)
    sampled_indices = [random.randint(0, len(points) - 1)]
    distances = np.full(len(points), np.inf)

    for _ in range(1, k):
        last_point = points[sampled_indices[-1]]
        dist = np.linalg.norm(points - last_point, axis=1)
        distances = np.minimum(distances, dist)
        next_index = np.argmax(distances)
        sampled_indices.append(next_index)

    return pcd.select_by_index(sampled_indices)

# === MAIN ===
original_pcd = load_point_cloud(file_path)

# Méthode 1 : Uniform
uniform_pcd = original_pcd.random_down_sample(uniform_ratio)
uniform_pcd.paint_uniform_color([1, 0, 0])  # rouge

# Méthode 2 : FPS
fps_pcd = farthest_point_sampling(original_pcd, min(fps_nb_points, len(original_pcd.points)))
fps_pcd.paint_uniform_color([0, 1, 0])  # vert

# Méthode 3 : Voxel
voxel_pcd = original_pcd.voxel_down_sample(voxel_size)
voxel_pcd.paint_uniform_color([0, 0, 1])  # bleu

# Original (en gris)
original_pcd.paint_uniform_color([0.5, 0.5, 0.5])

# === AFFICHAGE COMPARATIF ===
o3d.visualization.draw_geometries(
    [original_pcd.translate((-15, -15, 0)),
     uniform_pcd.translate((0, 0, 0)),
     fps_pcd.translate((15, 15, 0)),
     voxel_pcd.translate((30, 30, 0))],
    window_name="Comparaison Sampling (Gris=Original, Rouge=Uniforme, Vert=FPS, Bleu=Voxel)",
    point_show_normal=False
)
