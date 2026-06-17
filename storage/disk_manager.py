"""
Package storage - Module disk_manager.py
Tính toán dung lượng lưu trữ theo khối phân vùng ổ đĩa.
"""

from math import ceil


def calculate_disk_blocks(size_bytes: int, block_size: int = 4096) -> int:
    """
    Tính số block ổ đĩa (4KB) mà tệp tin chiếm dụng, làm tròn lên.

    Code cũ dùng int(size / 4096) + 1 luôn cộng thêm 1 dù không cần,
    dẫn đến tính dư block. math.ceil() xử lý chính xác:
        - 4096 bytes  -> ceil(1.0) = 1 block  (code cũ: 2 — sai)
        - 4097 bytes  -> ceil(1.0002) = 2 blocks (code cũ: 2 — tình cờ đúng)
        - 8200 bytes  -> ceil(2.002) = 3 blocks (code cũ: 3 — tình cờ đúng)
    """
    return ceil(size_bytes / block_size)