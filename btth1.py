# (1) Phân tích – Thiết kế giải pháp
# ---------------------------------------------------------
# Hàm phụ trợ:
# - clean_logs(raw_input: str) -> List[str]
#   Input: chuỗi log thô (có ký tự rác, nhiều log cách nhau dấu ;)
#   Output: danh sách log đã làm sạch
#   Luồng xử lý:
#       + Tạo bảng ánh xạ bằng str.maketrans() để loại bỏ ký tự !@#$.
#       + Dùng translate() để áp dụng bảng ánh xạ cho chuỗi.
#       + Dùng split(';') để tách thành list.
#       + strip() từng phần tử để loại bỏ khoảng trắng dư thừa.
#
# - filter_high_alerts(records: List[str]) -> List[str]
#   Input: danh sách log thô đã làm sạch
#   Output: danh sách log nguy hiểm (ERROR/CRITICAL)
#   Luồng xử lý:
#       + Dùng List Comprehension duyệt records.
#       + Giữ lại log chứa "error" hoặc "critical" (không phân biệt hoa thường).
#
# - mask_ip(logs: List[str]) -> List[str]
#   Input: danh sách log nguy hiểm
#   Output: danh sách log đã mã hóa IP
#   Luồng xử lý:
#       + Duyệt từng log, split() thành các từ.
#       + Nếu từ chứa dấu ".", coi là IP.
#       + Tách IP thành các phần bằng split('.'), thay 2 phần cuối bằng "*".
#       + Ghép lại thành IP mới, thay thế trong log.
#       + Nếu không có IP thì giữ nguyên.
#
# - main() vòng lặp chính
#   Hiển thị menu, gọi các hàm tương ứng.
#
# Giải pháp:
# - str.maketrans() tạo bảng ánh xạ ký tự → translate() xử lý nhanh hơn vòng lặp.
# - List Comprehension giúp lọc dữ liệu gọn gàng, hiệu quả.
# - Edge cases:
#   + Nếu raw_logs trống khi lọc/mã hóa → báo "Chưa có dữ liệu log".
#   + Nếu log không có IP → giữ nguyên log.
# ---------------------------------------------------------

# (2) Triển khai code

raw_logs = []
processed_logs = []

def clean_logs(raw_input):
    """Làm sạch dữ liệu log thô"""
    trans_table = str.maketrans("", "", "!@#$")
    cleaned = raw_input.translate(trans_table)
    logs = [log.strip() for log in cleaned.split(";") if log.strip()]
    return logs

def filter_high_alerts(records):
    """Lọc log nguy hiểm (ERROR/CRITICAL)"""
    return [log for log in records if "error" in log.lower() or "critical" in log.lower()]

def mask_ip(logs):
    """Mã hóa địa chỉ IP trong log"""
    masked = []
    for log in logs:
        words = log.split()
        new_words = []
        for w in words:
            if "." in w:
                parts = w.split(".")
                if len(parts) == 4:
                    w = ".".join(parts[:2] + ["*", "*"])
            new_words.append(w)
        masked.append(" ".join(new_words))
    return masked

# Vòng lặp chính
while True:
    print("\n============= SECURITY LOG ANALYZER =============")
    print("1. Nhập và làm sạch dữ liệu Log thô")
    print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
    print("3. Mã hóa địa chỉ IP (Masking)")
    print("4. Đóng hệ thống")
    print("=================================================")
    choice = input("Chọn chức năng (1-4): ")

    if choice == "1":
        print("--- NẠP DỮ LIỆU LOG ---")
        raw_input = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
        raw_logs = clean_logs(raw_input)
        print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")

    elif choice == "2":
        if not raw_logs:
            print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
        else:
            print("--- LỌC CẢNH BÁO ---")
            processed_logs = filter_high_alerts(raw_logs)
            if processed_logs:
                print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
                for log in processed_logs:
                    print("-", log)
            else:
                print("Không có cảnh báo nguy hiểm nào.")

    elif choice == "3":
        if not processed_logs:
            print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1 và 2.")
        else:
            print("--- MÃ HÓA IP ---")
            masked = mask_ip(processed_logs)
            print("Báo cáo log an toàn:")
            for i, log in enumerate(masked, start=1):
                print(f"{i}. {log}")

    elif choice == "4":
        print("Đóng hệ thống. Cảm ơn bạn đã sử dụng!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-4!")
