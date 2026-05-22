# 📊 Personal Finance Manager - Cấu Trúc Dự Án & Hướng Dẫn Kỹ Thuật

Chào mừng bạn đến với **Personal Finance Manager** (Ứng dụng Quản lý Chi tiêu Cá nhân). Dự án được thiết kế chuyên nghiệp dựa trên kiến trúc **MVC (Model - View - Controller)** kết hợp với lớp nghiệp vụ **Service Layer**, phân tách cực kỳ khoa học giữa logic nghiệp vụ, giao diện người dùng và cơ sở dữ liệu.

Tài liệu này cung cấp cái nhìn toàn diện về cấu trúc thư mục hiện tại của dự án, chức năng cụ thể của từng module và cách vận hành hệ thống.

---

## 📁 Sơ đồ Cấu trúc Thư mục Hiện tại

Dưới đây là cây thư mục thực tế của dự án, được tổ chức theo module chuyên biệt:

```text
finance_manager/
├── main.py                          # Entry point của ứng dụng
├── generate_data.py                 # Script sinh dữ liệu mẫu 1000 giao dịch (Mới)
├── requirements.txt                 # Khai báo thư viện phụ thuộc (customtkinter, pandas, matplotlib, v.v.)
├── huong_dan_su_dung.pdf            # Sách hướng dẫn sử dụng cho người dùng cuối
├── QA_Report.md                     # Báo cáo kiểm định chất lượng phần mềm
│
├── models/
│   └── database.py                  # Khởi tạo SQLite DB, định nghĩa bảng và nạp danh mục mặc định
│
├── services/
│   └── finance_service.py           # CRUD giao dịch/ngân sách/tiết kiệm, xử lý file CSV bằng Pandas
│
├── controllers/
│   └── main_controller.py           # Điều phối viên kết nối View và Service, xử lý luồng (Threading)
│
├── utils/
│   └── logger.py                    # Cấu hình log ứng dụng ghi file và console
│
├── data/
│   └── finance.db                   # File Cơ sở dữ liệu SQLite tĩnh
│
└── views/                           # Giao diện người dùng phân rã theo khối chức năng (Modular UI)
    ├── __init__.py
    │
    ├── core/                        # Khung xương chính của ứng dụng
    │   ├── theme_styles.py          # Định nghĩa hệ thống màu sắc (Theme), font chữ và CSS-like token
    │   ├── ui_decorators.py         # Trang trí UI (hiệu ứng hover, border premium, bo góc thẻ)
    │   ├── header_view.py           # Thanh tìm kiếm trên cùng và các nút bấm chức năng chính
    │   └── main_window.py           # Cửa sổ chính, quản lý phân trang và chuyển đổi các layout con
    │
    ├── transactions/                # Khối quản lý giao dịch
    │   ├── transaction_table.py     # Bảng lưới giao dịch hỗ trợ phân trang, checkbox chọn hàng loạt
    │   ├── transaction_dialog.py    # Form thêm/sửa giao dịch tích hợp lịch (Calendar popup)
    │   ├── filter_dialog.py         # Popup bộ lọc nâng cao (loại, khoảng tiền, ngày bắt đầu/kết thúc)
    │   └── time_filter_dropdown.py  # Menu bộ lọc mốc thời gian nhanh (Tháng này, tháng trước, quý, năm)
    │
    ├── dashboard/                   # Khối phân tích tài chính (Dashboard & Analytics)
    │   ├── dashboard_window.py      # Cửa sổ Dashboard tổng hợp chứa các tab điều hướng
    │   └── tabs/
    │       ├── base_tab.py          # Lớp cơ sở (Abstract Base) cho tất cả các tab
    │       ├── stats_tab.py         # Trực quan hóa dữ liệu (Biểu đồ tròn cơ cấu, đường xu hướng MA 3 tháng)
    │       ├── budget_tab.py        # Thiết lập hạn mức ngân sách, sao chép ngân sách tháng trước
    │       ├── savings_tab.py       # Thiết lập và theo dõi tiến độ tiết kiệm thông qua thanh đo trực quan
    │       └── alerts_tab.py        # Đánh giá ngân sách và đưa ra cảnh báo khẩn cấp (vượt hạn/sắp vượt hạn)
    │
    ├── categories/                  # Khối quản lý danh mục chi tiêu
    │   └── category_manager_dialog.py # Form thêm/sửa/xóa danh mục tài chính trực tiếp
    │
    └── common/                      # Các thành phần dùng chung (Reusable UI Components)
        ├── summary_card.py          # Thẻ tóm tắt thông số tài chính (Số dư, Thu nhập, Chi tiêu, Giao dịch)
        ├── toast_notification.py    # Thông báo pop-up hoạt họa (Success/Error/Warning) cực kỳ hiện đại
        ├── loading_dialog.py        # Cửa sổ chờ khi thực hiện tác vụ nặng (Import/Export dữ liệu lớn)
        └── help_dialog.py           # Bảng tra cứu phím tắt nhanh và thông tin trợ giúp người dùng
```

---

## 🛠️ Chi Tiết Chức Năng Từng Thành Phần

### 1. Khởi chạy Ứng dụng (`main.py`)

- **Điểm xuất phát (Entry Point):** Gọi khởi tạo cơ sở dữ liệu (`initialize_db`), sau đó tạo các phiên bản của `MainWindow` (View) và `MainController` (Controller).
- **Kết nối cơ chế MVC:** Thực hiện tiêm phụ thuộc (Dependency Injection) bằng cách truyền đối tượng View và Controller cho nhau để chúng phối hợp nhịp nhàng, cuối cùng kích hoạt vòng lặp chính của giao diện (`mainloop`).

### 2. Mô hình Dữ liệu (`models/database.py`)

- Định cấu hình và thiết lập kết nối SQLite qua context manager `db_session`.
- Khởi tạo 4 bảng dữ liệu cốt lõi nếu chưa tồn tại:
  1. `transactions`: Lưu trữ lịch sử giao dịch (`date`, `amount`, `category`, `type`, `note`).
  2. `categories`: Lưu trữ danh sách danh mục phân loại chi tiêu/thu nhập.
  3. `budgets`: Lưu hạn mức ngân sách cho từng danh mục theo tháng.
  4. `savings_goals`: Lưu mục tiêu tích lũy theo tháng.
- Tự động nạp dữ liệu danh mục mặc định gồm: _Ăn uống, Di chuyển, Tiền thuê, Giải trí, Tiền lương, Khác_ khi khởi động ứng dụng lần đầu.

### 3. Tầng Xử lý Nghiệp vụ & Phân tích Pandas (`services/finance_service.py`)

- Thực thi toàn bộ lệnh truy vấn SQL tương tác với SQLite DB.
- **Tích hợp Pandas:**
  - `import_from_csv`: Đọc file CSV, tự động loại bỏ cột `id` để DB tự sinh, đồng bộ định dạng ngày giờ qua `pd.to_datetime` và nạp nhanh vào cơ sở dữ liệu thông qua `to_sql`.
  - `export_to_csv`: Xuất toàn bộ giao dịch hoặc nhóm giao dịch đã chọn ra file CSV bằng phương thức `to_csv` mạnh mẽ.
- **Phân tích Số liệu Tài chính:**
  - `get_expenses_by_category`: Phân nhóm giao dịch chi tiêu (`groupby('category')`) để tính cơ cấu phần trăm chi tiêu.
  - `get_spending_trend`: Nhóm dữ liệu theo tháng (`resample('ME')`), sau đó áp dụng thuật toán trung bình động 3 tháng gần nhất (`rolling(window=3).mean()`) để tính toán xu hướng tài chính một cách khoa học.

### 4. Bộ Điều phối Trung tâm (`controllers/main_controller.py`)

- Đóng vai trò lớp trung gian nhận các tín hiệu sự kiện từ View, thực thi các nghiệp vụ tương ứng ở Service và cập nhật kết quả ngược lại cho View.
- **Xử lý Đa luồng (Threading):** Chạy nền các tác vụ nặng như `import_csv`, `export_csv`, hoặc tải nạp biểu đồ bằng luồng riêng (`threading.Thread`), hiển thị loading dialog để tránh hiện tượng treo hoặc giật đơ giao diện người dùng (UI Thread).
- Điều phối bộ lọc tìm kiếm thời gian thực, sắp xếp cột dữ liệu và định dạng tiền tệ.

### 5. Giao Diện Người Dùng Tối Tân (`views/`)

Được chia nhỏ thành 5 module nghiệp vụ chính:

#### 🎨 Lớp Nền & Giao Diện Gốc (`views/core/`)

- `theme_styles.py`: Chứa các bảng màu HSL cao cấp, tông màu Dark Mode bóng bẩy và các cấu hình màu trạng thái (badge xanh lá cho Thu nhập, đỏ cho Chi tiêu, vàng cảnh báo).
- `ui_decorators.py`: Chứa các hàm hỗ trợ trang trí UI, tạo hiệu ứng chuyển màu (Gradients) và hiệu ứng di chuột (Hover effects) mượt mà.
- `header_view.py`: Giao diện đỉnh trang, cung cấp ô tìm kiếm nhanh (kèm cơ chế phản hồi phím gõ `<KeyRelease>`) và các phím chức năng cốt lõi.
- `main_window.py`: Frame mẹ chứa bảng dữ liệu và thanh tổng quan tài chính. Nó liên kết trực tiếp với Controller để cập nhật dữ liệu.

#### 💸 Lưới Giao Dịch & Nhập liệu (`views/transactions/`)

- `transaction_table.py`: Bảng giao dịch cực kỳ tối ưu, hỗ trợ check chọn nhiều dòng để thực hiện xóa/xuất hàng loạt, phân trang tiện lợi, hiển thị biểu tượng trạng thái trực quan và menu chuột phải (Context Menu) cho phép **Nhân bản (Duplicate)** nhanh một bản ghi.
- `transaction_dialog.py`: Popup biểu mẫu nhập liệu giao dịch, ngăn chặn nhập sai kiểu dữ liệu và liên kết với cửa sổ lịch trực tiếp.
- `filter_dialog.py` & `time_filter_dropdown.py`: Cung cấp bộ lọc đa chiều (theo danh mục, số tiền, ngày tháng cụ thể hoặc lọc nhanh theo mốc thời gian preset như _Hôm nay, Tháng này, Tháng trước, Quý trước_).

#### 📈 Dashboard Phân Tích (`views/dashboard/`)

- `dashboard_window.py`: Cửa sổ tổng hợp phân tích, tổ chức giao diện theo dạng Tabs để quản lý khoa học.
- `stats_tab.py`: Tích hợp thư viện đồ họa **Matplotlib** để trực quan hóa số liệu tài chính thành 2 biểu đồ động: Cơ cấu chi tiêu bằng biểu đồ tròn (Pie Chart) và Biểu đồ xu hướng (Line Chart) dự báo chi tiêu.
- `budget_tab.py`: Giao diện đặt hạn mức chi tiêu cho từng danh mục kèm chức năng sao chép thông minh hạn mức từ tháng trước sang tháng sau chỉ bằng 1 click.
- `savings_tab.py`: Theo dõi mục tiêu tích lũy theo tháng, vẽ thanh tiến trình phần trăm đạt được và tự động cập nhật số liệu.
- `alerts_tab.py`: Tự động quét thực tế chi tiêu đối chiếu với hạn mức đã đặt. Đưa ra cảnh báo đỏ 🔴 nếu chi vượt quá 100%, hoặc cảnh báo vàng 🟡 nếu chi chạm ngưỡng cảnh giới từ 80% trở lên.

#### 🗂️ Quản Lý Danh Mục (`views/categories/`)

- `category_manager_dialog.py`: Khu vực thiết lập danh mục chi tiêu/thu nhập. Khi người dùng thêm hoặc sửa tên danh mục, hệ thống sẽ tự động cập nhật đồng bộ các giao dịch cũ đang thuộc danh mục đó trong cơ sở dữ liệu.

#### 💡 Các Thành Phần Dùng Chung (`views/common/`)

- `summary_card.py`: Các khối hiển thị dữ liệu tổng quan với icon và màu nền gradient cao cấp.
- `toast_notification.py`: Hộp thoại thông báo trượt (Toast) hiển thị góc màn hình phản hồi thành công hoặc lỗi một cách sang trọng.
- `loading_dialog.py`: Vòng xoay tiến trình hiển thị khi đang import/export dữ liệu lớn.
- `help_dialog.py`: Danh sách tổng hợp phím tắt nhanh của ứng dụng giúp người dùng nâng cao năng suất thao tác (`Ctrl + N` để thêm mới, `Ctrl + F` để tìm kiếm, `Delete` để xóa nhanh dòng đã chọn).

---

## 🚀 Tính Năng Tiện Ích Mới Thêm: Sinh Dữ Liệu Tự Động (`generate_data.py`)

Tệp tin [generate_data.py](file:///d:/Desktop/finance_manager/generate_data.py) là công cụ hỗ trợ sinh dữ liệu mẫu vô cùng hữu ích.

### Chức năng chính:

- **Tạo 1000 giao dịch** ngẫu nhiên một cách thông minh chỉ trong vài giây.
- **Có thể tùy biến danh sách danh mục:** Danh sách các danh mục và loại thu/chi có thể sửa đổi dễ dàng trực tiếp trong code hàm `generate_finance_csv(...)`.
- **Số liệu siêu thực tế:**
  - Áp dụng phân phối xác suất (Ăn uống xuất hiện nhiều nhất, Lương và Thuê nhà xuất hiện định kỳ mỗi tháng một lần dựa trên trọng số).
  - Khung số tiền dao động thực tế theo từng nhóm hàng hóa (VND) và được làm tròn đến đơn vị nghìn đồng.
  - Phân bổ mốc thời gian giao dịch tự nhiên, chủ yếu rơi vào khung giờ hoạt động trong ngày từ 7h - 22h.
  - Tự động sắp xếp dòng dữ liệu tăng dần theo thời gian trước khi lưu thành file `transactions_1000.csv` chất lượng cao.

Để sinh dữ liệu mới, chạy lệnh:

```bash
python generate_data.py
```

---

## 💻 Hướng Dẫn Cài Đặt & Khởi Chạy Nhanh

1. **Khởi tạo môi trường ảo (Khuyên dùng):**

   ```bash
   python -m venv venv
   .\venv\Scripts\activate   # Trên Windows
   ```

2. **Cài đặt các thư viện phụ thuộc:**

   ```bash
   pip install -r requirements.txt
   ```

3. **Khởi chạy ứng dụng:**

   ```bash
   python main.py
   ```

4. **Trải nghiệm ứng dụng:**
   - Sử dụng phím tắt `Ctrl + N` để thêm nhanh giao dịch.
   - Trực quan hóa chi tiêu bằng cách nhấn nút "Thống kê" tại thanh công cụ phía trên.
   - Nhập file `transactions_1000.csv` vừa tạo vào ứng dụng bằng nút "Nhập CSV" để trải nghiệm đầy đủ các tính năng phân tích biểu đồ nâng cao!
