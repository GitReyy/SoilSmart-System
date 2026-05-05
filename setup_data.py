import kagglehub
import shutil
import os

print("Memulai proses pengunduhan dataset...")

# Download dataset dari Kaggle (disimpan di folder cache sistem)
path = kagglehub.dataset_download("fuadkahfi/dataset-tanah")
print("Path asli dataset (cache):", path)

# Menentukan folder tujuan di dalam proyek kita
dest_folder = "dataset"

# Mengecek dan menyalin file dari cache ke folder proyek
if not os.path.exists(dest_folder):
    print(f"Menyalin dataset ke folder ./{dest_folder} ...")
    shutil.copytree(path, dest_folder)
    print("Selesai! Dataset sekarang sudah ada di folder proyekmu.")
else:
    print(f"Folder '{dest_folder}' sudah ada. Silakan hapus terlebih dahulu jika ingin mengunduh ulang.")