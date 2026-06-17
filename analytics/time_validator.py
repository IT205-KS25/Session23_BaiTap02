"""
Package analytics - Module time_validator.py
Xác thực và phân tích mốc thời gian tải lên.
"""

from datetime import datetime


def parse_and_inspect_date(date_str: str) -> datetime | None:
    """
    Parse chuỗi ngày tháng định dạng 'YYYY-MM-DD'.
    Dùng try-except bẫy ValueError khi ngày không hợp lệ (vd: 2026-06-31)
    thay vì để chương trình sập như code cũ dùng slice string thủ công.

    Returns:
        Đối tượng datetime nếu hợp lệ, None nếu lỗi.
    """
    try:
        return datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        return None