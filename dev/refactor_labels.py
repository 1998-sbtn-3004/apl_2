import os
import shutil


def refactor_yolo_labels(base_dir):
    """
    Refactors YOLO annotation files (.txt) based on a custom mapping.
    It processes both 'train' and 'val' label folders.
    """

    # 1. Define the Old ID to New ID mapping
    # Old ID: [0: freier Parkplatz, 1: belegter Parkplatz, 2: Straße, 3: Auto, 4: Absperrung]
    # New ID: [0: free_spot, 1: occupied_spot]

    id_map = {
        0: 0,  # freier Parkplatz -> free_spot (ID 0)
        2: 1,  # belegter Parkplatz -> occupied_spot (ID 1)
        #2: 2  # straße -> stree (ID 2)
        # IDs 1, 3, and 4 are deliberately excluded (Street, Car, Barrier)
    }

    # Folders containing the original .txt files
    label_folders = [
        os.path.join(base_dir, 'labels', 'train'),
        os.path.join(base_dir, 'labels', 'val')
    ]

    print("Starting label refactoring...")

    for folder in label_folders:
        if not os.path.exists(folder):
            print(f"Skipping folder: {folder} (Does not exist)")
            continue

        temp_folder = folder + '_temp'
        if os.path.exists(temp_folder):
            shutil.rmtree(temp_folder)
        os.makedirs(temp_folder)

        processed_count = 0

        for filename in os.listdir(folder):
            if filename.endswith('.txt'):
                original_path = os.path.join(folder, filename)
                new_path = os.path.join(temp_folder, filename)

                new_lines = []
                with open(original_path, 'r') as f:
                    lines = f.readlines()

                for line in lines:
                    parts = line.strip().split()
                    if not parts:
                        continue

                    old_id = int(parts[0])

                    # Check if the old ID is in our map (i.e., if it's a parking spot)
                    if old_id in id_map:
                        new_id = id_map[old_id]
                        # Rewrite the line with the new ID, keeping the coordinates
                        new_line = f"{new_id} {' '.join(parts[1:])}\n"
                        new_lines.append(new_line)

                # Write the new, filtered, and re-indexed lines to the temporary file
                if new_lines:
                    with open(new_path, 'w') as f:
                        f.writelines(new_lines)
                    processed_count += 1

        # Replace original folder with the refactored one
        shutil.rmtree(folder)
        os.rename(temp_folder, folder)
        print(f"✅ Successfully processed and updated {processed_count} files in: {folder}")

    print("\nRefactoring complete! Your labels are now focused on 2 classes.")


# --- Set the base directory to your YOLODataset folder ---
# Replace this with your actual path! (D:\personal\uni\applied_robotics\docs\pics\YOLODataset)
DATASET_PATH = r"C:\Users\noel.seifert\Documents\personal\uni\applied-robotics\docs\pics\YOLODataset"

if __name__ == '__main__':
    refactor_yolo_labels(DATASET_PATH)