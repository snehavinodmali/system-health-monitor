
import os
import shutil
from monitor import disk_usage, folder_size, largest_files, human_size


class Check:
    def __init__(self, name):
        self.name = name

    def run(self):
        pass


class DiskSpaceCheck(Check):
    def __init__(self, path, min_free_percent):
        super().__init__("Disk Space")
        self.path = path
        self.min_free_percent = min_free_percent

    def run(self):
        total, used, free = disk_usage(self.path)
        free_percent = (free / total) * 100

        if free_percent < self.min_free_percent:
            status = "FAIL"
        elif free_percent < self.min_free_percent + 10:
            status = "WARN"
        else:
            status = "OK"

        return {
            "name": self.name,
            "status": status,
            "detail": f"Free disk space: {free_percent:.2f}%"
        }


class FolderSizeCheck(Check):
    def __init__(self, path, max_folder_mb):
        super().__init__("Folder Size")
        self.path = path
        self.max_folder_mb = max_folder_mb

    def run(self):
        size = folder_size(self.path)
        size_mb = size / (1024 * 1024)

        if size_mb > self.max_folder_mb:
            status = "FAIL"
        elif size_mb > self.max_folder_mb * 0.8:
            status = "WARN"
        else:
            status = "OK"

        return {
            "name": self.name,
            "status": status,
            "detail": f"Folder size: {human_size(size)}"
        }


class LargeFileCheck(Check):
    def __init__(self, path):
        super().__init__("Large Files")
        self.path = path

    def run(self):
        files = largest_files(self.path, 5)

        return {
            "name": self.name,
            "status": "OK",
            "detail": f"Found {len(files)} large files"
        }
