import os
import random
import numpy as np
import open3d as o3d

def load_pts_file(file_path):
    points = []
    with open(file_path, 'r') as f:
        for line in f:
            if line.strip() == "":
                continue
            parts = line.strip().split()
            if len(parts) >= 3:
                point = list(map(float, parts[:3]))
                points.append(point)
    return np.array(points)

def display_point_cloud(points):
    pcd = o3d.geometry.PointCloud()
    pcd.points = o3d.utility.Vector3dVector(points)
    o3d.visualization.draw_geometries([pcd])

def main():
    folder_path = "data_"
    supported_extensions = [".pts", ".xyz", ".txt"]
    classes = ["Buche", "Douglasie", "Eiche", "Esche", "Fichte", "Kiefer", "Roteiche"]

    # Iterate through class folders
    for cls in classes:
        class_folder = os.path.join(folder_path, cls)
        if not os.path.isdir(class_folder):
            print(f"Class folder '{cls}' not found.")
            continue

        # Collect files in the class folder
        files = [
            f for f in os.listdir(class_folder)
            if any(f.endswith(ext) for ext in supported_extensions)
        ]

        if len(files) < 2:
            print(f"Not enough files in class '{cls}' to display 2 examples.")
            continue

        # Select two random files and display their point clouds
        random_files = random.sample(files, 2)
        print(f"Displaying 2 examples for class '{cls}': {random_files}")
        for file in random_files:
            file_path = os.path.join(class_folder, file)
            points = load_pts_file(file_path)
            print(f"Displaying {file} with {len(points)} points.")
            display_point_cloud(points)

if __name__ == "__main__":
    main()