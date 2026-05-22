# Giải đáp các câu hỏi vấn đáp BTL (Personal Finance Manager)

Dưới đây là các câu trả lời chi tiết và chính xác nhất dựa trên kiến trúc mã nguồn thực tế và mô hình MVC kết hợp Service Layer của dự án **Quản lý Chi tiêu Cá nhân (Personal Finance Manager)**:

---

### 1. Chức năng này được xử lý logic trong file Python nào? Hàm xử lý sự kiện khi người dùng nhấn nút này nằm ở file nào?

*   **Hàm xử lý sự kiện giao diện (UI Event):**
    *   Mọi tương tác trên giao diện chính được định nghĩa trong View chính tại [main_window.py](file:///d:/Desktop/finance_manager/views/core/main_window.py).
    *   Ví dụ, khi người dùng nhấn nút **"Thêm giao dịch"**, sự kiện `command=self.open_transaction_window` trong hàm `setup_action_bar()` sẽ được kích hoạt. Phương thức này khởi tạo hộp thoại nhập liệu dạng popup [transaction_dialog.py](file:///d:/Desktop/finance_manager/views/transactions/transaction_dialog.py).
    *   Khi người dùng bấm **"Xác nhận"** trên biểu mẫu popup, hàm `save_transaction()` trong lớp `TransactionWindow` sẽ thu thập toàn bộ dữ liệu (ngày giờ, số tiền, loại, danh mục, ghi chú) và chuyển giao cho Controller.
*   **Hàm xử lý logic nghiệp vụ (Business Logic):**
    *   Nằm ở tệp bộ điều khiển [main_controller.py](file:///d:/Desktop/finance_manager/controllers/main_controller.py). Cụ thể, hàm `add_transaction()` hoặc `update_transaction()` tiếp nhận thông tin từ View, gọi hàm xử lý định dạng ngày tháng riêng tư `_parse_date()`, bọc trong các khối kiểm soát lỗi `try...except`, sau đó gửi yêu cầu lưu trữ xuống lớp Service.
    *   Lớp nghiệp vụ tài chính [finance_service.py](file:///d:/Desktop/finance_manager/services/finance_service.py) thực thi logic nghiệp vụ (ví dụ: `add_transaction()` hoặc `update_transaction()`) tương tác trực tiếp với cơ sở dữ liệu SQLite qua `db_session` từ [database.py](file:///d:/Desktop/finance_manager/models/database.py). Sau khi lưu thành công, Controller gọi View làm mới lịch sử và biểu đồ thống kê.

---

### 2. Nếu muốn thêm một dữ liệu mới vào bảng, nhóm phải sửa những file nào trong kiến trúc MVC?

Khi cần bổ sung thêm một cột thông tin mới (ví dụ: cột `image_path` để lưu ảnh hóa đơn giao dịch), nhóm sẽ cập nhật đồng bộ cả 3 lớp kiến trúc như sau:
1.  **Lớp Model ([database.py](file:///d:/Desktop/finance_manager/models/database.py)):**
    *   Cập nhật câu lệnh khởi tạo bảng `CREATE TABLE IF NOT EXISTS transactions` trong hàm `initialize_db()` để định nghĩa thêm cột `image_path TEXT`.
2.  **Lớp Service ([finance_service.py](file:///d:/Desktop/finance_manager/services/finance_service.py)):**
    *   Sửa đổi hàm `add_transaction()` và `update_transaction()` để bổ sung tham số `image_path` và cập nhật các câu lệnh SQL `INSERT INTO` và `UPDATE`.
    *   Đồng thời, cập nhật logic xử lý file CSV trong `import_from_csv()` và `export_to_csv()` để đảm bảo hỗ trợ cột mới này.
3.  **Lớp Controller ([main_controller.py](file:///d:/Desktop/finance_manager/controllers/main_controller.py)):**
    *   Cập nhật tham số nhận vào và truyền đi của các phương thức `add_transaction()` và `update_transaction()` để điều phối dữ liệu ảnh hóa đơn từ View xuống Service.
4.  **Lớp View:**
    *   **Form nhập liệu ([transaction_dialog.py](file:///d:/Desktop/finance_manager/views/transactions/transaction_dialog.py)):** Bổ sung các CTk Widget (như Button chọn ảnh, Label hiển thị đường dẫn) tại phương thức `setup_ui()` và thu thập giá trị đó trong `save_transaction()`.
    *   **Bảng hiển thị ([transaction_table.py](file:///d:/Desktop/finance_manager/views/transactions/transaction_table.py)):** Sửa đổi phương thức `add_row()` để vẽ thêm cột hiển thị icon/ảnh hóa đơn trên từng dòng giao dịch.

---

### 3. Nếu muốn thay đổi màu sắc ở chữ/button, hay thay đổi icon button thì cần thay đổi ở hàm nào?

*   **Thay đổi màu sắc, phông chữ và chủ đề hiển thị:**
    *   Toàn bộ hệ thống giao diện của dự án được cấu hình màu sắc đồng bộ thông qua tệp thiết lập phong cách [theme_styles.py](file:///d:/Desktop/finance_manager/views/core/theme_styles.py).
    *   Nhóm chỉ cần chỉnh sửa các hằng số màu sắc được khai báo tập trung tại đây như: `PANEL_BG` (Màu nền panel), `BORDER_COLOR` (Màu viền), `ACCENT_BLUE` (Màu xanh chủ đạo), `ACCENT_RED` (Màu đỏ cảnh báo), `ACCENT_GREEN` (Màu xanh thu nhập) hay `TEXT_MAIN` và hệ thống font chữ `FONT_LABEL`, `FONT_BUTTON`. Thay đổi tại tệp này sẽ cập nhật giao diện trên toàn bộ ứng dụng.
*   **Thay đổi Icon hiển thị trên các Button:**
    *   Tất cả các biểu tượng được quản lý tập trung tại lớp View chính [main_window.py](file:///d:/Desktop/finance_manager/views/core/main_window.py).
    *   Cụ thể nằm trong phương thức khởi tạo biểu tượng **`load_icons()`**. Khi muốn thay đổi icon, nhóm chỉ cần sao chép tệp ảnh mới (định dạng PNG) vào thư mục `assets/icons/` với tên tương ứng, hoặc chỉnh sửa đường dẫn tệp trong hàm này, hệ thống sẽ tự động tải ảnh mới bằng `ctk.CTkImage`.

---

### 4. Trong model, nhóm đã sử dụng pandas và numpy để tính toán thống kê như thế nào? Mô tả code load CSV.

Dự án tích hợp sâu thư viện `pandas` tại lớp nghiệp vụ tài chính [finance_service.py](file:///d:/Desktop/finance_manager/services/finance_service.py) để khai thác sức mạnh xử lý dữ liệu lớn và lập báo cáo:
*   **Đọc và ghi tệp dữ liệu CSV (Load CSV):**
    *   Sử dụng phương thức `pd.read_csv(filepath)` trong hàm `import_from_csv()` để nạp dữ liệu thô. Nhóm chuẩn hóa dữ liệu ngày tháng bằng `pd.to_datetime()` và loại bỏ cột khóa chính `id` để DB tự động sinh sequence, sau đó lưu trực tiếp vào database cực kỳ nhanh chóng qua phương thức tích hợp sẵn `df.to_sql('transactions', conn, if_exists='append', index=False)`.
*   **Tính toán thống kê báo cáo:**
    *   **Thống kê cơ cấu chi tiêu (`get_expenses_by_category()`):** Lọc các giao dịch có loại là 'Chi tiêu', sau đó dùng hàm gom nhóm `groupby('category')['amount'].sum().reset_index()` để tính tổng số tiền chi tiêu theo từng danh mục.
    *   **Dự báo xu hướng chi tiêu bằng đường trung bình động (`get_spending_trend()`):** Nhóm chuyển dữ liệu chi tiêu thành chuỗi thời gian thông qua cột ngày tháng làm chỉ mục, resample theo tháng `resample('ME')['amount'].sum().reset_index()`. Để phân tích xu hướng mượt mà, nhóm áp dụng thuật toán **Trung bình động trượt 3 tháng (Moving Average)** bằng hàm `.rolling(window=3, min_periods=1).mean()`, giúp làm mịn các biến động ngắn hạn để dự báo chính xác xu hướng.

---

### 5. Nếu dùng numpy để xử lý mảng, ví dụ về một hàm numpy được sử dụng và lý do không dùng Python thuần?

Mặc dù `pandas` đã bao bọc và xử lý hầu hết các tác vụ mảng (thông qua mảng lõi `numpy` bên dưới), nếu nhóm muốn tối ưu chuyên sâu bằng cách nhập trực tiếp thư viện `numpy`:
*   **Ví dụ sử dụng:**
    *   Tính toán độ lệch chuẩn của các khoản chi tiêu hàng ngày để tìm ra các khoản chi tiêu biến động bất thường: `std_dev = np.std(df['amount'].to_numpy())`.
    *   Xác định ngưỡng chi tiêu cao thuộc phân khúc 95% bằng hàm phân vị: `threshold_95 = np.percentile(df['amount'].to_numpy(), 95)`.
*   **Lý do lựa chọn NumPy thay vì dùng vòng lặp Python thuần:**
    *   **Vectorization (Vector hóa):** NumPy thực hiện các phép toán trực tiếp trên toàn bộ mảng dữ liệu song song (thông qua mã nguồn tối ưu bằng ngôn ngữ C bên dưới) thay vì chạy vòng lặp tuần tự từng phần tử một.
    *   **Tốc độ vượt trội:** Với tập dữ liệu lớn hàng chục ngàn dòng giao dịch, việc sử dụng vòng lặp `for` của Python thuần để tính tổng hay độ lệch chuẩn sẽ cực kỳ chậm và tốn tài nguyên. NumPy cho hiệu suất nhanh gấp hàng trăm lần và tiết kiệm bộ nhớ tối đa.

---

### 6. Nhóm đã sử dụng Layout Manager nào để đáp ứng yêu cầu auto resize/align?

Nhóm kết hợp linh hoạt cả hai trình quản lý bố cục nâng cao là **`grid`** và **`pack`** để thiết kế giao diện responsive (tự động co giãn theo kích thước cửa sổ):
*   **Layout Manager `grid()` (Lưới):**
    *   Được áp dụng làm khung xương chính cho cấu trúc của [main_window.py](file:///d:/Desktop/finance_manager/views/core/main_window.py).
    *   Nhóm sử dụng cấu hình trọng số cột/dòng để định nghĩa khu vực nào được co giãn:
        ```python
        self.grid_rowconfigure(3, weight=1)
        self.grid_columnconfigure(0, weight=1)
        ```
        Điều này đảm bảo khi người dùng phóng to/thu nhỏ ứng dụng, khu vực bảng hiển thị giao dịch (`row=3`) sẽ tự động giãn nở để chiếm trọn phần diện tích trống, trong khi các thanh tiêu đề (`row=0`) hay thẻ tổng quan (`row=1`) vẫn giữ nguyên tỷ lệ chiều cao hợp lý.
*   **Layout Manager `pack()` (Hộp xếp):**
    *   Được sử dụng bên trong các Frame con như thẻ Metric Strip, khung biểu mẫu nhập liệu hay phân trang.
    *   Các tùy chọn `fill="both"`, `expand=True` hoặc `fill="x"` giúp các thành phần con tự động tràn đều và căn giữa một cách mượt mà theo kích thước của vùng chứa cha.

---

### 7. Logic kiểm tra input validation ở lớp nào (View hay Controller) và tại sao?

Nhóm áp dụng nguyên tắc phân tách trách nhiệm trong thiết kế hệ thống, chia logic kiểm tra đầu vào (validation) thành 2 lớp phòng thủ:
*   **Lớp kiểm tra định dạng hiển thị (View Validation):**
    *   Thực hiện ngay trên giao diện popup [transaction_dialog.py](file:///d:/Desktop/finance_manager/views/transactions/transaction_dialog.py).
    *   Phương thức `format_amount_input()` tự động lọc các ký tự lạ, thêm dấu phẩy phân tách hàng nghìn theo thời gian thực khi người dùng gõ. Đồng thời, hàm `save_transaction()` kiểm tra nhanh xem trường số tiền nhập vào có phải số hợp lệ hay không. Nếu có lỗi định dạng thô, View sẽ phát tín hiệu cảnh báo Toast ngay lập tức để cải thiện trải nghiệm người dùng mà không cần làm phiền đến Controller hay Database.
*   **Lớp kiểm tra nghiệp vụ hệ thống (Controller Validation):**
    *   Thực hiện tại [main_controller.py](file:///d:/Desktop/finance_manager/controllers/main_controller.py).
    *   Controller bọc chặt chẽ các trường dữ liệu trước khi chuyển giao xuống DB. Ví dụ phương thức `_parse_date()` chịu trách nhiệm phân tích chuỗi ngày giờ từ định dạng người dùng nhập (`DD/MM/YYYY HH:MM`) sang định dạng chuẩn SQLite (`YYYY-MM-DD HH:MM:SS`). Nếu người dùng cố tình nhập sai cấu trúc ngày, Controller sẽ chặn lại và báo ngược lại View hiển thị lỗi một cách an toàn.

---

### 8. Nhóm đã tùy chỉnh Widget Table như thế nào? Cách đổi màu dòng theo điều kiện?

Thay vì sử dụng Widget bảng mặc định rất đơn điệu và khó tùy biến của Tkinter (`ttk.Treeview`), nhóm đã tự xây dựng một bộ bảng dữ liệu hiện đại, sang trọng tại [transaction_table.py](file:///d:/Desktop/finance_manager/views/transactions/transaction_table.py):
*   **Cách tùy biến Widget Table:**
    *   Sử dụng lớp `ctk.CTkScrollableFrame` làm khung chứa cuộn. Mỗi hàng giao dịch trong bảng thực chất là một đối tượng `ctk.CTkFrame` độc lập chứa các cột là Checkbox, Badge loại giao dịch (Chi tiêu/Thu nhập), Label thời gian, danh mục, số tiền, ghi chú và các nút chức năng (Sửa/Xóa).
*   **Cách thay đổi màu dòng theo điều kiện:**
    *   Trong phương thức `add_row()` của bảng giao dịch:
        *   **Màu sắc theo loại giao dịch:** Cột badge trạng thái tự động sử dụng màu nền dịu và chữ màu đỏ `ACCENT_RED` nếu loại là **"Chi tiêu"**, hoặc chữ màu xanh `ACCENT_GREEN` nếu loại là **"Thu nhập"**.
        *   **Màu sắc theo trạng thái chọn:** Khi người dùng tích chọn checkbox ở đầu dòng, sự kiện `toggle_row_selection()` sẽ thay đổi màu nền của cả khung hàng `CTkFrame` đó thành màu xanh lam đậm `#1E3A8A` để làm nổi bật dòng đang thao tác hàng loạt, và trả về màu `transparent` khi bỏ chọn.

---

### 9. Nếu chuyển đổi sang Custom Tkinter / PyQT, phải viết lại phần nào? Có đổi Controller không?

*   **Hiện trạng hệ thống:** Dự án hiện tại **đã đang sử dụng CustomTkinter** làm thư viện thiết kế UI chính để đạt giao diện thẩm mỹ cao, hỗ trợ bo góc mượt mà và chế độ tối (Dark Mode) cao cấp.
*   **Nếu cần chuyển đổi sang framework đồ họa khác (ví dụ PyQt6 / PySide6):**
    *   **Phần cần viết lại:** Nhóm chỉ cần viết lại toàn bộ phần giao diện thuộc thư mục **`views/`** (chuyển đổi các Widget như `ctk.CTkButton` thành `QPushButton`, thiết lập lại Layout bằng cơ chế của Qt và thay đổi cơ chế bind sự kiện từ `command` sang Signal/Slot).
    *   **Có cần thay đổi Controller không?** Câu trả lời là **KHÔNG**. Nhờ tuân thủ nghiêm ngặt mô hình kiến trúc **MVC**, lớp Controller ([main_controller.py](file:///d:/Desktop/finance_manager/controllers/main_controller.py)) và lớp nghiệp vụ [finance_service.py](file:///d:/Desktop/finance_manager/services/finance_service.py) hoạt động hoàn toàn độc lập với công nghệ hiển thị. Controller chỉ giao tiếp với View qua các phương thức giao tiếp chung (như `view.show_message()`, `view.update_history()`), do đó phần logic nghiệp vụ và cơ sở dữ liệu được giữ nguyên vẹn 100%.

---

### 10. Tính năng Import CSV 10.000 dòng mất 5 giây. Không dùng Asynctask thì xảy ra hiện tượng gì?

Tkinter hoạt động theo cơ chế đơn luồng (Single-threaded) và mọi tác vụ vẽ giao diện, bắt sự kiện chuột/bàn phím đều được xử lý tuần tự trên luồng chính (**Main Thread** - nơi chạy vòng lặp `mainloop()`).
*   Nếu không sử dụng tác vụ bất đồng bộ (Asynctask/Threading) mà chạy trực tiếp hàm import CSV nặng (quét 10,000 dòng, phân tích chuỗi, ghi SQLite mất 5 giây) trên Main Thread, luồng chính sẽ bị nghẽn (blocked).
*   **Hiện tượng xảy ra:** Cửa sổ ứng dụng sẽ ngay lập tức rơi vào trạng thái **"Not Responding" (đóng băng/treo cứng)**. Toàn bộ nút bấm, thanh cuộn, hiệu ứng loading của ứng dụng sẽ bị tê liệt hoàn toàn, màn hình có thể bị mờ đi. Người dùng không thể thực hiện bất kỳ thao tác nào cho đến khi luồng chính hoàn tất việc ghi DB sau 5 giây đó.

---

### 11. Cách sử dụng luồng (Thread/Async) để Import CSV không treo GUI? Cách cập nhật bảng?

Nhóm giải quyết triệt để vấn đề treo giao diện bằng cách ứng dụng thư viện **`threading`** của Python kết hợp với hàng đợi sự kiện của Tkinter trong [main_controller.py](file:///d:/Desktop/finance_manager/controllers/main_controller.py):
*   **Chạy luồng nền (Background Thread):**
    *   Trong hàm `import_csv()`, nhóm bọc tác vụ đọc file nặng vào một hàm con `task()`.
    *   Sau đó khởi chạy tác vụ này trên một tiến trình luồng độc lập:
        ```python
        threading.Thread(target=task, daemon=True).start()
        ```
        Nhờ vậy, luồng nền chạy việc đọc CSV và ghi cơ sở dữ liệu một cách âm thầm, luồng chính của Tkinter vẫn tự do xử lý đồ họa giúp ứng dụng hoạt động mượt mà, đồng thời hiển thị hộp thoại chờ quay tròn [loading_dialog.py](file:///d:/Desktop/finance_manager/views/common/loading_dialog.py).
*   **Cách cập nhật bảng dữ liệu an toàn (Thread-safe):**
    *   Vì Tkinter không an toàn đối với đa luồng (not thread-safe), việc gọi trực tiếp các phương thức thay đổi giao diện từ luồng nền sẽ dẫn đến xung đột bộ nhớ và làm sập ứng dụng.
    *   Nhóm sử dụng cơ chế lập lịch sự kiện an toàn của Tkinter: **`self.view.after(0, lambda: self._on_import_success())`**. Hàm `after(0, ...)` sẽ đẩy lệnh cập nhật bảng hiển thị và lệnh đóng hộp thoại chờ vào hàng đợi sự kiện của Main Thread, giúp giao diện cập nhật kết quả mới một cách hoàn toàn an toàn và mượt mà.

---

### 12. Xử lý lỗi (Error handling) khi sử dụng REST API (requests)?

*(Mặc dù ứng dụng hiện tại vận hành offline trên cơ sở dữ liệu SQLite cục bộ, dưới đây là phương án thiết kế kiến trúc chuẩn mực của nhóm nếu mở rộng kết nối REST API)*:
*   **Bọc và bắt ngoại lệ mạng:**
    *   Khi gọi API thông qua thư viện `requests`, toàn bộ tác vụ sẽ được đặt trong khối `try...except` để kiểm soát các lỗi kết nối:
        ```python
        try:
            response = requests.get(api_url, timeout=5)
            response.raise_for_status() # Tự động ném ngoại lệ nếu nhận mã lỗi HTTP 4xx hoặc 5xx
            data = response.json()
        except requests.exceptions.Timeout:
            # Xử lý sự cố khi máy chủ phản hồi quá lâu
        except requests.exceptions.RequestException as e:
            # Xử lý tất cả các sự cố kết nối, sai địa chỉ IP, mất mạng...
        ```
*   **Phản hồi lên giao diện người dùng:**
    *   Nếu phát hiện lỗi (ví dụ lỗi 401 Unauthorized do hết hạn token hoặc mất kết nối mạng), luồng nền sẽ bắt exception và gửi tín hiệu an toàn về luồng chính.
    *   View sẽ tiếp nhận và gọi lớp thông báo Toast màu đỏ sang trọng [toast_notification.py](file:///d:/Desktop/finance_manager/views/common/toast_notification.py) thông qua phương thức `self.view.show_error("Lỗi kết nối", "Kết nối tới máy chủ thất bại, vui lòng thử lại!")`, giúp người dùng nắm bắt thông tin rõ ràng mà ứng dụng không bị sập hay treo.

---

### 13. Xử lý ngoại lệ (Exception Handling) cho thao tác "Xóa thông tin" như thế nào?

Tác vụ xóa thông tin là thao tác nhạy cảm, có nguy cơ ảnh hưởng đến tính toàn vẹn dữ liệu. Do đó, nhóm xây dựng cơ chế xử lý ngoại lệ vô cùng chặt chẽ từ View cho đến Service:
*   **Xác nhận hành vi người dùng (View Layer):**
    *   Trước khi thực hiện xóa (đơn lẻ hoặc hàng loạt), View luôn hiển thị một hộp thoại cảnh báo dạng Yes/No cảnh báo: `"Bạn muốn xoá giao dịch đã chọn không?"`. Chỉ khi người dùng chọn `Yes` mới gửi tiếp yêu cầu đi.
*   **Bọc xử lý lỗi bảo vệ (Controller Layer):**
    *   Trong [main_controller.py](file:///d:/Desktop/finance_manager/controllers/main_controller.py), hàm `delete_transactions()` bọc hoàn toàn logic gọi DB trong khối `try...except`:
        ```python
        def delete_transactions(self, ids: list):
            try:
                self.service.delete_transactions(ids)
                self.view.show_message("Thành công", "Xóa thành công!")
                self.refresh_dashboard()
                self.refresh_history()
            except Exception as e:
                logger.error(f"Lỗi khi xóa các giao dịch: {str(e)}", exc_info=True)
                self.view.show_error("Lỗi", f"Không thể xóa: {str(e)}")
        ```
*   **Giao dịch an toàn ở lớp dưới (Model & Service Layer):**
    *   Ở [finance_service.py](file:///d:/Desktop/finance_manager/services/finance_service.py), lệnh xóa được thực thi bên trong phiên làm việc an toàn `with db_session(commit=True)`.
    *   Nếu quá trình xóa xảy ra lỗi (như database bị khóa tập tin, lỗi truy cập vật lý hoặc vi phạm ràng buộc), SQLite sẽ kích hoạt cơ chế `conn.rollback()` được cấu hình sẵn trong `db_session` để hủy bỏ toàn bộ thay đổi tạm thời, đưa cơ sở dữ liệu về trạng thái an toàn trước đó. Ngoại lệ sau đó được ném ngược lên Controller để ghi nhận log chi tiết bằng `logger.error` và hiển thị thông báo lỗi chi tiết `show_error` lên màn hình để đảm bảo ứng dụng không bao giờ bị crash bất ngờ.
