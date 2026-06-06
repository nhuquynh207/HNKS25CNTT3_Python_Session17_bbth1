processed_logs = []
raw_logs = []

def clean_value():
    global raw_logs
    print("--- NẠP GIỮ LIỆU LOG ---")
    user_input = input("Nhập chuỗi log thô (cách nhau boiwe giấu phẩy):")
    if not user_input.strip():
        print("Dữ liệu không đc để trống!")
        return
    trash = "!@#$"
    clean = str.maketrans("","",trash)
    clean_sting = user_input.translate(clean)
    raw_logs = [log.strip() for log in clean_sting.split(";") if log.strip()]

    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")

def filter_warning_logs():
    global raw_logs, processed_logs
    if not raw_logs:
        print("\nChưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return

    print("\n--- LỌC CẢNH BÁO ---")
    processed_logs = [
        log
        for log in raw_logs
        if "error" in log.lower() or "critical" in log.lower()
    ]

    if processed_logs:
        print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
        for log in processed_logs:
            print(f"- {log}")
    else:
        print("Không tìm thấy cảnh báo nguy hiểm nào (ERROR/CRITICAL).")

def mask_ip_addresses():
    global processed_logs
    if not processed_logs:
        print("\nChưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return []

    print("\n--- MÃ HÓA IP ---")
    masked_logs = []

    for log in processed_logs:
        words = log.split()
        new_words = []

        for word in words:
            parts = word.split(".")
            if len(parts) == 4 and all(part.isdigit() for part in parts):
                masked_ip = f"{parts[0]}.{parts[1]}.*.*"
                new_words.append(masked_ip)
            else:
                new_words.append(word)

        masked_logs.append(" ".join(new_words))

    print("Báo cáo log an toàn:")
    for idx, log in enumerate(masked_logs, 1):
        print(f"{idx}. {log}")

    return masked_logs        

def main():
    while True:
        choice = input("""============= SECURITY LOG ANALYZER =============
1. Nhập và làm sạch dữ liệu Log thô
2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)
3. Mã hóa địa chỉ IP (Masking)
4. Đóng hệ thống
=================================================
Chọn chức năng (1-4):""")
        match choice:
            case '1':
                clean_value()
            case '2':
                filter_warning_logs()
            
            case '3':
                mask_ip_addresses()
            case '4':
                print("kết thúc chương trình !!!")

main()