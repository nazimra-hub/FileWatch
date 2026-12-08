
import hashlib
import os

def hash_file(path):
    sha256_hash = hashlib.sha256()

    with open(path, "rb") as file:
        while True:
            chunk = file.read(4096)

            if not chunk:
                break

            sha256_hash.update(chunk)

    return sha256_hash.hexdigest()


test_folder = "test_folder"

if not os.path.isdir(test_folder):
    print("Error: Test folder does not exist!")

else:
    for filename in os.listdir(test_folder):
        file_path = os.path.join(test_folder, filename)

        if os.path.isfile(file_path):
            try:
                file_hash = hash_file(file_path)
                print(f"{filename}: {file_hash}")

            except OSError as error:
                print(f"Cannot read {filename}: {error}")
