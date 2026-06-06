# constants.py
# Định nghĩa các hằng số màu sắc, kích thước và cấu hình cho ứng dụng

# Kích thước màn hình
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800

# Cấu hình Grid (Lưới bản đồ)
GRID_SIZE = 720  # Kích thước lưới vuông (720x720)
ROWS = 45        # Số dòng (45x45 giúp ô lưới có kích thước 16px chẵn)
COLS = 45        # Số cột

# Vị trí của Grid trên màn hình
GRID_OFFSET_X = 30
GRID_OFFSET_Y = 40

# Chi phí địa hình (Trọng số)
DEFAULT_COST = 1
MUD_COST = 5
WATER_COST = 10

# Bảng màu sắc (HEX chuyển đổi sang RGB)
# Theme: Modern Cyberpunk / Dark Mode Premium
COLOR_BG = (15, 23, 42)          # Slate 900 (Nền chính)
COLOR_SIDEBAR_BG = (30, 41, 59)  # Slate 800 (Nền thanh điều khiển)
COLOR_GRID_LINE = (51, 65, 85)   # Slate 700 (Đường lưới)

COLOR_EMPTY = (30, 41, 59)       # Slate 800 (Ô trống)
COLOR_BARRIER = (2, 6, 23)       # Slate 950 (Vật cản/Tường)
COLOR_START = (6, 182, 212)      # Cyan 500 (Điểm xuất phát)
COLOR_END = (244, 63, 94)        # Rose 500 (Điểm kết thúc)

# Địa hình có trọng số (Khó đi)
COLOR_MUD = (120, 113, 108)      # Stone 500 (Đường bùn cát - chậm vừa)
COLOR_WATER = (2, 132, 199)      # Sky 600 (Vùng ngập nước - rất chậm)

# Các trạng thái duyệt của thuật toán (Có hiệu ứng phát sáng nhẹ bằng màu chuyển tiếp)
COLOR_CLOSED = (79, 70, 229)     # Indigo 600 (Các ô đã duyệt xong)
COLOR_OPEN = (20, 184, 166)      # Teal 500 (Các ô đang chờ duyệt)
COLOR_PATH = (234, 179, 8)       # Yellow 500 (Đường đi tối ưu tìm được)

# Màu chữ và nút bấm
COLOR_TEXT = (241, 245, 249)     # Slate 100 (Chữ sáng)
COLOR_TEXT_MUTED = (148, 163, 184) # Slate 400 (Chữ phụ)
COLOR_BUTTON = (51, 65, 85)      # Slate 700 (Màu nút bình thường)
COLOR_BUTTON_HOVER = (71, 85, 105) # Slate 600 (Màu nút khi rê chuột)
COLOR_BUTTON_ACTIVE = (6, 182, 212) # Cyan 500 (Màu nút đang được chọn)
COLOR_BORDER = (100, 116, 139)   # Slate 500 (Đường viền)

# Font chữ mặc định
FONT_FAMILY = "Segoe UI"
