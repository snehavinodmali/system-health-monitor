
import os
import shutil
from datetime import datetime


# 1. Check disk usage
def disk_usage(path):
    total, used, free = shutil.disk_usage(path)
    return total, used, free


# 2. Calculate folder size
def folder_size(path):
    total_size = 0

    for root, dirs, files in os.walk(path):
        for file in files:
            filepath = os.path.join(root, file)

            try:
                total_size += os.path.getsize(filepath)
            except OSError:
                pass

    return total_size


# 3. Find largest files
def largest_files(path, n):
    files_list = []

    for root, dirs, files in os.walk(path):
        for file in files:
            filepath = os.path.join(root, file)

            try:
                size = os.path.getsize(filepath)
                files_list.append((size, filepath))
            except OSError:
                pass

    files_list.sort(reverse=True)

    return files_list[:n]


# 4. Convert bytes into KB, MB, GB
def human_size(num_bytes):
    size = float(num_bytes)

    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if size < 1024:
            return f"{size:.2f} {unit}"

        size = size / 1024

    return f"{size:.2f} PB"


def count_extensions(path):
    extensions = {}

    for root, dirs, files in os.walk(path):
        for file in files:
            ext = os.path.splitext(file)[1].lower()

            if ext:
                extensions[ext] = extensions.get(ext, 0) + 1

    return extensions

# 5, 6 and 7. Main program
def main():
    
    path = input("Enter folder path (press Enter for current folder): ")

    if path == "":
        path = os.getcwd()

    if not os.path.isdir(path):
        print("Invalid folder path!")
        return

    total, used, free = disk_usage(path)

    size = folder_size(path)

    big_files = largest_files(path, 5)
    extension_counts = count_extensions(path)
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    free_percent = (free / total) * 100

    print("\n========== SYSTEM HEALTH REPORT ==========")

    print("Time:", now)

    print("\nDISK USAGE")
    print("Total Space:", human_size(total))
    print("Used Space:", human_size(used))
    print("Free Space:", human_size(free))
    print("Free Disk Percentage:", round(free_percent, 2), "%")

    print("\nFOLDER SIZE")
    print("Folder:", path)
    print("Total Folder Size:", human_size(size))

    print("\n5 LARGEST FILES")

    for file_size, filepath in big_files:
        print(human_size(file_size), "-", filepath)
    
    print("\nFILE EXTENSION SUMMARY")

    for ext, count in sorted(extension_counts.items()):
        word = "file" if count == 1 else "files"
        print(ext, ":", count, word)

    print("\n==========================================")

    # Save summary in health_log.txt
    with open("health_log.txt", "a") as f:
        f.write(
            f"{now} | Free Disk: {free_percent:.2f}% | "
            f"Folder Size: {human_size(size)}\n"
        )

    print("\nReport saved in health_log.txt")

    print("\n==========================================")

    # Save summary in health_log.txt
    with open("health_log.txt", "a") as f:
        f.write(
            f"{now} | Free Disk: {free_percent:.2f}% | "
            f"Folder Size: {human_size(size)}\n"
        )

    print("\nReport saved in health_log.txt")


if __name__ == "__main__":
    main()
