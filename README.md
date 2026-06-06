# Hệ Thống Tìm Đường Thông Minh - Bản Đồ Giả Lập

Dự án này là một ứng dụng Python trực quan hóa các thuật toán tìm đường (Pathfinding) trên bản đồ giả lập lưới 2D tương tác bằng thư viện **Pygame**. Ứng dụng cung cấp giao diện đồ họa hiện đại (Premium Dark Theme), cho phép người dùng tự vẽ bản đồ, tạo mê cung tự động, thêm địa hình có trọng số (đầm lầy, vùng nước) và quan sát cách các thuật toán tìm kiếm đường đi ngắn nhất hoạt động từng bước dưới dạng hoạt ảnh sinh động.

---

## 🚀 Hướng Dẫn Cài Đặt và Chạy Chương Trình

Chương trình được phát triển bằng ngôn ngữ Python. Dưới đây là các bước để cài đặt và khởi chạy trên hệ điều hành Windows:

### Bước 1: Chuẩn bị môi trường Python
Đảm bảo bạn đã cài đặt Python (phiên bản khuyến nghị: từ `3.8` trở lên). Nếu chưa, bạn có thể tải về từ trang chủ [python.org](https://www.python.org/).

### Bước 2: Cài đặt thư viện Pygame
Mở môi trường dòng lệnh (Command Prompt / PowerShell / Terminal) và di chuyển vào thư mục của dự án:
```bash
cd e:/AI
```

Sau đó chạy lệnh sau để tự động cài đặt thư viện Pygame từ file `requirements.txt`:
```bash
pip install -r requirements.txt
```
*(Hoặc có thể cài đặt trực tiếp bằng lệnh: `pip install pygame`)*

### Bước 3: Chạy ứng dụng
Khởi động chương trình bằng lệnh:
```bash
python main.py
```

---

## 🎮 Hướng Dẫn Sử Dụng Giao Diện

1. **Thiết lập Điểm bắt đầu (Start) và Điểm kết thúc (End):**
   - Click chuột trái đầu tiên trên lưới sẽ tạo ra điểm **Bắt đầu (Màu xanh lục/Cyan)**.
   - Click chuột trái lần tiếp theo trên lưới sẽ tạo ra điểm **Kết thúc (Màu đỏ/Rose)**.

2. **Vẽ chướng ngại vật & địa hình:**
   - Sau khi đã đặt điểm bắt đầu và kết thúc, giữ và rê chuột trái trên lưới để vẽ loại địa hình đang được chọn trong mục **"2. CÔNG CỤ VẼ ĐỊA HÌNH"**:
     - **Tường (Barrier)**: Vật cản không thể đi xuyên qua (Màu đen đậm).
     - **Bùn (Cost=5)**: Địa hình di chuyển chậm, chi phí gấp 5 lần ô bình thường (Màu xám nâu).
     - **Nước (Cost=10)**: Địa hình di chuyển rất chậm, chi phí gấp 10 lần ô bình thường (Màu xanh dương).
   - Giữ và rê chuột phải trên một ô để xóa ô đó trở về trạng thái ô trống mặc định.

3. **Chọn thuật toán:**
   - Trong menu bên phải, nhấp vào một trong các thuật toán muốn chạy thử:
     - **A\* (Tối ưu nhất)**: Thuật toán tìm đường ngắn nhất hiệu quả nhất sử dụng heuristic.
     - **Dijkstra**: Tìm đường tối ưu dựa trên chi phí thực tế, phù hợp cho lưới có trọng số (đầm lầy, nước).
     - **BFS (Breadth-First Search)**: Tìm kiếm theo chiều rộng (chỉ tối ưu trên lưới không trọng số).
     - **DFS (Depth-First Search)**: Tìm kiếm theo chiều sâu (không đảm bảo tìm được đường ngắn nhất).
     - **Greedy Best-First Search**: Tìm kiếm tham lam dựa vào khoảng cách ước lượng tới đích.

4. **Tốc độ mô phỏng:**
   - Bạn có thể lựa chọn tốc độ vẽ hoạt ảnh tìm kiếm: **Nhanh**, **Vừa**, hoặc **Chậm**.

5. **Điều khiển và Thống kê:**
   - Click **CHẠY TÌM ĐƯỜNG**: Chương trình sẽ bắt đầu trực quan hóa đường đi từng bước. Bạn có thể nhấn phím `ESC` để dừng/hủy nhanh quá trình đang tìm kiếm.
   - Click **Tạo Mê Cung DFS**: Tự động tạo một mê cung ngẫu nhiên phức tạp bằng thuật toán duyệt chiều sâu có quay lui.
   - Click **Xóa Đường Đi**: Xóa hoạt ảnh đường đi đã tìm, giữ nguyên bản đồ tường và địa hình đã vẽ.
   - Click **Reset Bản Đồ**: Xóa sạch toàn bộ lưới bản đồ về mặc định.
   - **Bảng Thống Kê**: Hiển thị thời gian chạy thực tế (ms), số lượng nút đã được duyệt qua, chiều dài đường đi (số ô) và tổng chi phí di chuyển.

---

## 🛠️ Cấu Trúc Mã Nguồn

Dự án được cấu trúc theo tính module hóa rõ ràng:
- **`main.py`**: Điểm khởi chạy chính. Quản lý vòng lặp chương trình, tương tác chuột, bàn phím và xử lý vẽ UI bằng Pygame.
- **`constants.py`**: Chứa toàn bộ cấu hình hệ thống bao gồm kích thước lưới, bảng màu Modern Cyberpunk rực rỡ, trọng số địa hình.
- **`node.py`**: Định nghĩa lớp `Node` đại diện cho một ô lưới bản đồ. Quản lý các thuộc tính vị trí, chi phí đi qua, màu sắc và danh sách các ô lân cận.
- **`algorithms.py`**: Triển khai các thuật toán tìm đường thông minh dưới dạng generator để đồng bộ vẽ hoạt ảnh không gây đơ giao diện.
- **`maze.py`**: Chứa thuật toán tạo mê cung ngẫu nhiên Backtracking.
