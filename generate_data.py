import csv
import random
import os
from datetime import datetime, timedelta

def generate_finance_csv(
    file_path: str = "transactions_1000.csv",
    num_records: int = 1000,
    categories_dict: dict = None,
    start_date_str: str = "2026-01-01",
    end_date_str: str = "2026-05-22"
):
    """
    Sinh ngẫu nhiên dữ liệu giao dịch tài chính thực tế và xuất ra file CSV.
    
    Tham số:
    - file_path: Đường dẫn lưu file CSV kết quả.
    - num_records: Số lượng dòng giao dịch cần sinh ra (mặc định: 1000).
    - categories_dict: Từ điển chứa danh mục và loại giao dịch tương ứng (Thu nhập / Chi tiêu).
    - start_date_str: Ngày bắt đầu khoảng thời gian giao dịch (định dạng YYYY-MM-DD).
    - end_date_str: Ngày kết thúc khoảng thời gian giao dịch (định dạng YYYY-MM-DD).
    """
    
    # 1. Danh sách Danh mục có thể TÙY CHỈNH dễ dàng ở đây:
    if categories_dict is None:
        categories_dict = {
            # === Chi tiêu (Expense) ===
            "Ăn uống": "Chi tiêu",
            "Di chuyển": "Chi tiêu",
            "Tiền thuê": "Chi tiêu",
            "Giải trí": "Chi tiêu",
            "Mua sắm": "Chi tiêu",
            "Sức khỏe": "Chi tiêu",
            "Giáo dục": "Chi tiêu",
            "Khác": "Chi tiêu",
            
            # === Thu nhập (Income) ===
            "Tiền lương": "Thu nhập",
            "Thưởng": "Thu nhập",
            "Đầu tư": "Thu nhập",
            "Phụ cấp": "Thu nhập"
        }
        
    # 2. Định nghĩa trọng số xuất hiện của từng danh mục để dữ liệu sinh ra thực tế nhất
    # Ví dụ: Ăn uống xuất hiện nhiều nhất, Tiền thuê nhà & Lương chỉ xuất hiện rất ít (mỗi tháng 1 lần)
    category_weights = {
        "Ăn uống": 35.0,
        "Di chuyển": 15.0,
        "Tiền thuê": 1.0,
        "Giải trí": 10.0,
        "Mua sắm": 10.0,
        "Sức khỏe": 3.0,
        "Giáo dục": 2.0,
        "Tiền lương": 2.0,
        "Thưởng": 1.0,
        "Đầu tư": 3.0,
        "Phụ cấp": 3.0,
        "Khác": 15.0
    }
    
    # Lấy trọng số tương ứng với các danh mục thực tế đang có
    cats = list(categories_dict.keys())
    weights = [category_weights.get(c, 5.0) for c in cats]
    
    # 3. Các mẫu ghi chú (note) tương ứng với từng danh mục để sinh dữ liệu sinh động
    sample_notes = {
        "Ăn uống": [
            "Ăn trưa văn phòng", "Cà phê cuối tuần", "Mua đồ ăn sáng", 
            "Ăn tối cùng gia đình", "Trà sữa nhâm nhi", "Lẩu nướng với bạn bè", 
            "Ăn vặt chiều", "Đi chợ mua đồ nấu ăn", "Mua trái cây"
        ],
        "Di chuyển": [
            "Đổ xăng xe máy", "Đặt Grab đi làm", "Vé xe bus tháng", 
            "Bảo dưỡng xe máy định kỳ", "Rửa xe máy", "Đặt GrabCar đi chơi"
        ],
        "Tiền thuê": [
            "Thanh toán tiền nhà tháng", "Tiền nhà + điện nước", "Tiền dịch vụ chung cư"
        ],
        "Giải trí": [
            "Xem phim chiếu rạp", "Mua game Steam", "Đăng ký gói Netflix", 
            "Đi hát Karaoke", "Xem liveshow ca nhạc", "Đi chơi công viên"
        ],
        "Mua sắm": [
            "Mua quần áo mới", "Mua giày thể thao", "Sắm đồ dùng gia đình", 
            "Mua sách kỹ năng", "Mua mỹ phẩm", "Mua quà tặng sinh nhật"
        ],
        "Sức khỏe": [
            "Mua thuốc tây tại Pharmacity", "Khám sức khỏe răng miệng", 
            "Mua thực phẩm chức năng", "Thẻ tập Gym/Yoga tháng", "Mua khẩu trang & nước rửa tay"
        ],
        "Giáo dục": [
            "Mua khóa học Udemy", "Đăng ký học tiếng Anh", "Mua tài liệu ôn thi", 
            "Mua sách chuyên ngành", "Học phí kỹ năng mềm"
        ],
        "Tiền lương": [
            "Nhận lương công ty chính thức", "Lương dự án freelance", "Lương làm thêm ngoài giờ"
        ],
        "Thưởng": [
            "Thưởng hiệu suất tháng tốt", "Thưởng dự án hoàn thành xuất sắc", 
            "Thưởng lễ tết Dương lịch", "Thưởng quý"
        ],
        "Đầu tư": [
            "Lợi nhuận chốt lời cổ phiếu", "Lãi tiết kiệm ngân hàng định kỳ", 
            "Lợi nhuận tiền điện tử", "Cổ tức nhận được"
        ],
        "Phụ cấp": [
            "Tiền hỗ trợ ăn trưa", "Hỗ trợ xăng xe & điện thoại từ công ty", "Tiền tiêu vặt được cho"
        ],
        "Khác": [
            "Chi phí phát sinh không tên", "Mừng cưới bạn thân", "Quyên góp từ thiện", 
            "Cho bạn mượn tiền", "Sửa đồ gia dụng hỏng"
        ]
    }
    
    # 4. Khoảng giá trị số tiền (amount) tương đối thực tế cho từng danh mục (VND)
    amount_ranges = {
        "Ăn uống": (20000, 350000),
        "Di chuyển": (15000, 150000),
        "Tiền thuê": (2500000, 7000000),
        "Giải trí": (50000, 600000),
        "Mua sắm": (100000, 2500000),
        "Sức khỏe": (50000, 1200000),
        "Giáo dục": (200000, 4000000),
        "Tiền lương": (10000000, 35000000),
        "Thưởng": (500000, 6000000),
        "Đầu tư": (300000, 5000000),
        "Phụ cấp": (300000, 1500000),
        "Khác": (10000, 500000)
    }
    
    # 5. Phân tích khoảng thời gian
    start_dt = datetime.strptime(start_date_str, "%Y-%m-%d")
    end_dt = datetime.strptime(end_date_str, "%Y-%m-%d")
    delta_seconds = int((end_dt - start_dt).total_seconds())
    
    records = []
    
    print(f"[START] Generating {num_records} transactions...")
    
    # 6. Tạo danh sách các dòng dữ liệu ngẫu nhiên
    for i in range(num_records):
        # Chọn ngẫu nhiên danh mục dựa trên trọng số
        category = random.choices(cats, weights=weights, k=1)[0]
        t_type = categories_dict[category]
        
        # Chọn ngẫu nhiên số tiền theo danh mục đã chọn
        min_amt, max_amt = amount_ranges.get(category, (20000, 500000))
        # Làm tròn số tiền đến hàng ngàn để thực tế hơn trong tiền tệ Việt Nam
        amount = float(random.randint(min_amt // 1000, max_amt // 1000) * 1000)
        
        # Chọn ngẫu nhiên thời gian trong khoảng start - end
        random_seconds = random.randint(0, delta_seconds)
        record_time = start_dt + timedelta(seconds=random_seconds)
        
        # Đảm bảo giờ giấc giao dịch phân bố tự nhiên (ví dụ hay giao dịch ban ngày hơn ban đêm)
        # Nếu rơi vào đêm muộn (0h - 6h sáng), có 80% khả năng chuyển sang giờ thức (7h - 22h)
        if 0 <= record_time.hour <= 5 and random.random() < 0.8:
            record_time = record_time.replace(hour=random.randint(7, 22), minute=random.randint(0, 59))
            
        date_str = record_time.strftime("%Y-%m-%d %H:%M:%S")
        
        # Chọn ngẫu nhiên ghi chú (note) tương ứng
        notes = sample_notes.get(category, ["Giao dịch tài chính"])
        note = random.choice(notes)
        
        records.append({
            "date": date_str,
            "amount": amount,
            "category": category,
            "type": t_type,
            "note": note
        })
        
    # 7. Sắp xếp lại danh sách giao dịch theo thời gian tăng dần trước khi lưu vào CSV
    records.sort(key=lambda x: x["date"])
    
    # 8. Ghi dữ liệu ra file CSV
    headers = ["date", "amount", "category", "type", "note"]
    try:
        with open(file_path, mode="w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            for row in records:
                writer.writerow(row)
        print(f"[SUCCESS] CSV file created successfully with {num_records} records at: {os.path.abspath(file_path)}")
    except Exception as e:
        print(f"[ERROR] Failed to write CSV file: {str(e)}")

if __name__ == "__main__":
    # Đường dẫn xuất file CSV ngay tại thư mục chứa ứng dụng
    csv_file = "transactions_1000.csv"
    
    # Khởi chạy hàm sinh 1000 giao dịch tài chính
    generate_finance_csv(
        file_path=csv_file,
        num_records=1000,
        start_date_str="2026-01-01",
        end_date_str="2026-05-22"
    )
