""" 
Câu 1:
Việc sử dụng "from math import *" không được khuyến khích vì:
- Import toàn bộ hàm của thư viện vào chương trình.
- Dễ gây trùng tên hàm hoặc biến.
- Khó đọc và bảo trì mã nguồn.
- Khó biết hàm nào đến từ thư viện nào.

Cách import phù hợp hơn:
import math
hoặc
from math import sqrt, sin, cos

Câu 2:
Để một thư mục trở thành Package cần có tệp:
__init__.py
Tác dụng:
- Đánh dấu thư mục là Package.
- Cho phép import các module bên trong thư mục.
- Hỗ trợ tổ chức chương trình theo từng nhóm chức năng.

Câu 3:
bai1.py
  |
  |--> core
  |      |--> geo_calculator.py
  |      |--> time_estimator.py
  |
  |--> utils
  |      |--> file_helper.py
  |
  |--> logs
"""
from datetime import datetime

from geo_calculator import calculate_distance
from time_estimator import predict_eta
from file_helper import create_log_dir

shipments = [
    {
        "id": "TRK-001",
        "from_lat": 21.0285,
        "from_lon": 105.8542,
        "to_lat": 10.8231,
        "to_lon": 106.6297,
        "depart": "2026-06-10 08:00:00",
        "deadline": "2026-06-11 12:00:00"
    },
    {
        "id": "TRK-002",
        "from_lat": 21.0285,
        "from_lon": 105.8542,
        "to_lat": 16.0544,
        "to_lon": 108.2022,
        "depart": "2026-06-10 09:30:00",
        "deadline": "2026-06-10 15:00:00"
    }
]

print("====== HỆ THỐNG ĐIỀU PHỐI RIKKEI LOGISTICS ======")

create_log_dir("logs")

print("[INFO] Khởi tạo hệ thống lưu trữ log hành trình... Thành công.")
print("-" * 70)

for shipment in shipments:
    distance = calculate_distance(
        shipment["from_lat"],
        shipment["from_lon"],
        shipment["to_lat"],
        shipment["to_lon"]
    )
    eta = predict_eta(shipment["depart"], distance)
    deadline = datetime.strptime(
        shipment["deadline"],
        "%Y-%m-%d %H:%M:%S"
    )
    print(f"\n[CHUYẾN XE {shipment['id']}]")
    print(f" + Khoảng cách vận chuyển: {distance:.2f} km")
    print(f" + Thời gian khởi hành: {shipment['depart']}")
    print(f" + Dự kiến cập bến (ETA): {eta}")
    if eta <= deadline:
        print(" + Trạng thái: AN TOÀN")
    else:
        print(
            f" + Trạng thái: CẢNH BÁO "
            f"(Deadline: {deadline.strftime('%H:%M:%S')})"
        )