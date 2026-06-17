"""
Rikkei Media - Hệ thống kiểm tra và phân loại tệp tin media.
main.py là điểm khởi chạy duy nhất của ứng dụng.

Phần 1 - Câu hỏi kiến trúc (trả lời bằng comment):

1. Tác hại của "from datetime import *" và xung đột biến?
     → Import * đưa toàn bộ namespace của datetime vào scope hiện tại,
       bao gồm các tên: 'date', 'time', 'timezone', 'timedelta',...
       Nếu code đã có biến global "time = 120", sau khi "from datetime import *"
       biến đó bị ghi đè bằng class datetime.time — mọi chỗ dùng "time" sau đó
       sẽ nhận class thay vì số 120, gây lỗi logic âm thầm rất khó phát hiện.
       Cách đúng: "from datetime import datetime" hoặc "import datetime".

2. Hàm os nào tối ưu hơn os.mkdir() cho thư mục lồng nhau?
     → os.makedirs(path, exist_ok=True)
       os.mkdir() chỉ tạo 1 cấp và sập với FileExistsError nếu đã tồn tại.
       os.makedirs() tạo toàn bộ cây thư mục lồng nhau (media_vault/2026/video)
       và tham số exist_ok=True giúp bỏ qua hoàn toàn nếu đã tồn tại.

3. Cây thư mục sau khi tái cấu trúc:
     rikkei_media/
     |-- main.py
     |-- storage/
     │   |-- __init__.py
     │   |-- disk_manager.py   (calculate_disk_blocks)
     │   |-- io_helper.py      (safe_create_dir)
     |-- analytics/
         |-- __init__.py
         |-- time_validator.py (parse_and_inspect_date)
"""

from storage.disk_manager import calculate_disk_blocks
from storage.io_helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date

raw_files = [
    {"filename": "pod_ep1.mp3",        "size_bytes": 4500,   "duration_sec": 180, "upload_at": "2026-06-10"},
    {"filename": "movie_trailer.mp4",  "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"},
    {"filename": "clip_short.mp4",     "size_bytes": 8200,   "duration_sec": 15,  "upload_at": "2026-05-15"},
]

MEDIA_VAULT = "media_vault"

print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA ======")
safe_create_dir(MEDIA_VAULT)
print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất.")

success_count = 0
total_count   = len(raw_files)

for file_info in raw_files:
    filename   = file_info["filename"]
    size_bytes = file_info["size_bytes"]
    upload_at  = file_info["upload_at"]

    print("-" * 75)
    print(f"[TỆP TIN: {filename}]")

    upload_date = parse_and_inspect_date(upload_at)

    if upload_date is None:
        print(f" + Trạng thái phân loại: 🔴 THẤT BẠI (Lỗi: Định dạng ngày upload '{upload_at}' không tồn tại)")
        continue

    if filename.endswith(".mp4"):
        media_type = "video"
    elif filename.endswith(".mp3"):
        media_type = "audio"
    else:
        media_type = "other"

    disk_blocks = calculate_disk_blocks(size_bytes)

    storage_path = f"{MEDIA_VAULT}/{upload_date.year}/{media_type}"
    safe_create_dir(storage_path)

    print(f" + Dung lượng thực tế: {size_bytes:,} Bytes")
    print(f" + Số khối phân vùng (4KB Block): {disk_blocks} Blocks")
    print(f" + Trạng thái phân loại: 🟢 HỢP LỆ (Lưu trữ vào thư mục '{media_type}')")

    success_count += 1

print("=" * 56)
print(f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý {success_count}/{total_count} tệp tin thành công. Hệ thống ổn định.")