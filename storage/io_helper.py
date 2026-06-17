"""
Package storage - Module io_helper.py
Tiện ích thao tác an toàn với hệ thống file.
"""


import os


def safe_create_dir(path: str) -> None:
    """
    Tạo thư mục (kể cả thư mục lồng nhau) một cách an toàn.

    Dùng os.makedirs() thay cho os.mkdir() vì:
        - os.mkdir(): chỉ tạo 1 cấp, sập với FileExistsError nếu đã tồn tại.
        - os.makedirs(exist_ok=True): tạo toàn bộ cây thư mục lồng nhau
          (vd: media_vault/2026/video), bỏ qua nếu đã tồn tại — không bao giờ lỗi.
    """
    os.makedirs(path, exist_ok=True)