import os
import shutil

def copy_files_recursive(src, dst):
    if not os.path.exists(dst):
        os.makedirs(dst)

    for item in os.listdir(src):
        src_path = os.path.join(src, item)
        dst_path = os.path.join(dst, item)

        if os.path.isdir(src_path):
            copy_files_recursive(src_path, dst_path)
        else:
            shutil.copy(src_path, dst_path)
            print(f" * {src_path} -> {dst_path}")

