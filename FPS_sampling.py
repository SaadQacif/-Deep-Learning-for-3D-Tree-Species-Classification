import open3d as o3d
import numpy as np
import os
from pathlib import Path

# Paramètres sampling
fps_nb_points = 1024

# Dossier de données
data_dir = Path("data_")
output_dir = Path("sampled_data")
output_dir.mkdir(exist_ok=True)

# Fonction pour charger les points
def load_point_cloud(file_path):
    points = np.loadtxt(file_path, usecols=(0, 1, 2))
    pcd = o3d.geometry.PointCloud()
    pcd.points = o3d.utility.Vector3dVector(points)
    return pcd

# Fonction FPS
def farthest_point_sampling(pcd, k):
    points = np.asarray(pcd.points)
    sampled_indices = [np.random.randint(len(points))]
    distances = np.full(len(points), np.inf)

    for _ in range(1, k):
        last_point = points[sampled_indices[-1]]
        dist = np.linalg.norm(points - last_point, axis=1)
        distances = np.minimum(distances, dist)
        next_index = np.argmax(distances)
        sampled_indices.append(next_index)

    sampled_pcd = pcd.select_by_index(sampled_indices)
    return sampled_pcd

def save_as_xyz(pcd, file_path):
    points = np.asarray(pcd.points)
    np.savetxt(file_path, points, fmt="%.6f")


# Parcours des fichiers
for class_folder in data_dir.iterdir():
    if class_folder.is_dir():
        for file in class_folder.iterdir():
            if file.suffix.lower() in [".pts", ".xyz", ".txt"]:
                try:
                    print(f"Traitement : {file}")
                    pcd = load_point_cloud(file)

                    # Sampling : Farthest Point Sampling
                    fps_pcd = farthest_point_sampling(pcd, fps_nb_points)

                    # Sauvegarde
                    rel_path = file.relative_to(data_dir)
                    base_out = output_dir / rel_path.parent
                    base_out.mkdir(parents=True, exist_ok=True)

                    save_as_xyz(fps_pcd, base_out / f"{file.stem}_fps.xyz")

                except Exception as e:
                    print(f"Erreur avec {file}: {e}")
