import kagglehub

# Download latest version
path = kagglehub.dataset_download("marcelbiezunski/laliga-matches-dataset-2019-2025-fbref")

print("Path to dataset files:", path)