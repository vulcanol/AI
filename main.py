# main.py
import pygame
import sys
import time

from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, GRID_SIZE, ROWS, COLS,
    GRID_OFFSET_X, GRID_OFFSET_Y, COLOR_BG, COLOR_SIDEBAR_BG,
    COLOR_GRID_LINE, COLOR_TEXT, COLOR_TEXT_MUTED, COLOR_BUTTON,
    COLOR_BUTTON_HOVER, COLOR_BUTTON_ACTIVE, COLOR_BORDER,
    COLOR_START, COLOR_END, COLOR_BARRIER, COLOR_MUD, COLOR_WATER,
    COLOR_CLOSED, COLOR_OPEN, COLOR_PATH, FONT_FAMILY
)
from node import Node
from algorithms import a_star, dijkstra, bfs, dfs, greedy_bfs
from maze import generate_maze_dfs

class Button:
    def __init__(self, x, y, width, height, text, action_val, category, color=COLOR_BUTTON, text_color=COLOR_TEXT, radius=6):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.action_val = action_val
        self.category = category  # 'algo', 'brush', 'speed', 'action'
        self.color = color
        self.text_color = text_color
        self.radius = radius
        self.is_hovered = False
        self.is_active = False

    def draw(self, win, font):
        # Chọn màu sắc hiển thị dựa trên trạng thái
        draw_color = self.color
        text_color = self.text_color

        if self.is_active:
            draw_color = COLOR_BUTTON_ACTIVE
            text_color = COLOR_BG  # Chữ tối trên nền sáng Cyan để dễ đọc
        elif self.is_hovered:
            draw_color = COLOR_BUTTON_HOVER

        # Vẽ nền nút
        pygame.draw.rect(win, draw_color, self.rect, border_radius=self.radius)
        # Vẽ viền nút
        pygame.draw.rect(win, COLOR_BORDER, self.rect, width=1, border_radius=self.radius)

        # Render chữ
        text_surface = font.render(self.text, True, text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        win.blit(text_surface, text_rect)

    def check_hover(self, mouse_pos):
        self.is_hovered = self.rect.collidepoint(mouse_pos)
        return self.is_hovered

    def click(self, mouse_pos):
        return self.rect.collidepoint(mouse_pos)


def make_grid(rows, cols, width):
    """Khởi tạo lưới tọa độ 2D chứa các đối tượng Node"""
    grid = []
    node_size = width // rows
    for i in range(rows):
        grid.append([])
        for j in range(cols):
            node = Node(i, j, node_size)
            grid[i].append(node)
    return grid


def draw_grid_lines(win):
    """Vẽ bao quanh khung lưới tọa độ"""
    pygame.draw.rect(win, COLOR_GRID_LINE, (GRID_OFFSET_X - 1, GRID_OFFSET_Y - 1, GRID_SIZE + 2, GRID_SIZE + 2), width=2)


def draw_sidebar_labels(win, font_title, font_subtitle, font_section):
    """Vẽ tiêu đề các phần trên thanh Sidebar điều khiển"""
    # Vẽ nền thanh điều khiển
    pygame.draw.rect(win, COLOR_SIDEBAR_BG, (780, 40, 390, 720), border_radius=10)
    pygame.draw.rect(win, COLOR_BORDER, (780, 40, 390, 720), width=1, border_radius=10)

    # Tiêu đề chính
    title_surface = font_title.render("HỆ THỐNG TÌM ĐƯỜNG", True, COLOR_BUTTON_ACTIVE)
    win.blit(title_surface, (800, 60))
    subtitle_surface = font_subtitle.render("Bản đồ mô phỏng đường đi thông minh", True, COLOR_TEXT_MUTED)
    win.blit(subtitle_surface, (800, 90))

    # Chia dòng
    pygame.draw.line(win, COLOR_GRID_LINE, (800, 115), (1150, 115), 1)

    # Phần 1: Chọn thuật toán
    sec1_surface = font_section.render("1. CHỌN THUẬT TOÁN", True, COLOR_TEXT)
    win.blit(sec1_surface, (800, 130))

    # Phần 2: Chọn công cụ vẽ
    sec2_surface = font_section.render("2. CÔNG CỤ VẼ ĐỊA HÌNH", True, COLOR_TEXT)
    win.blit(sec2_surface, (800, 295))

    # Phần 3: Chọn tốc độ mô phỏng
    sec3_surface = font_section.render("3. TỐC ĐỘ MÔ PHỎNG", True, COLOR_TEXT)
    win.blit(sec3_surface, (800, 380))

    # Phần 4: Điều khiển chạy
    sec4_surface = font_section.render("4. ĐIỀU KHIỂN CHƯƠNG TRÌNH", True, COLOR_TEXT)
    win.blit(sec4_surface, (800, 465))

    # Phần 5: Thống kê kết quả
    sec5_surface = font_section.render("5. BẢNG THỐNG KÊ KẾT QUẢ", True, COLOR_TEXT)
    win.blit(sec5_surface, (800, 640))


def draw_stats_box(win, font_stats, font_stats_bold, stats, state):
    """Vẽ hộp thống kê kết quả chạy thuật toán"""
    stats_rect = pygame.Rect(800, 665, 350, 80)
    pygame.draw.rect(win, COLOR_BG, stats_rect, border_radius=6)
    pygame.draw.rect(win, COLOR_GRID_LINE, stats_rect, width=1, border_radius=6)

    # Chuyển đổi trạng thái sang tiếng Việt thân thiện
    state_mapping = {
        "idle": "Đang chờ...",
        "pathfinding": "Đang tìm đường...",
        "maze_generating": "Đang tạo mê cung...",
        "completed": "Tìm thấy đường thành công!",
        "no_path": "Không tìm thấy đường đi!"
    }
    vietnamese_state = state_mapping.get(state, "Sẵn sàng")

    # Hiển thị thông số
    # Trạng thái
    lbl_state = font_stats.render("Trạng thái: ", True, COLOR_TEXT_MUTED)
    val_state = font_stats_bold.render(vietnamese_state, True, COLOR_BUTTON_ACTIVE if state in ("completed", "pathfinding") else (COLOR_END if state == "no_path" else COLOR_TEXT))
    win.blit(lbl_state, (815, 675))
    win.blit(val_state, (915, 675))

    # Nút đã duyệt & Thời gian thực hiện
    lbl_nodes = font_stats.render("Nút đã duyệt: ", True, COLOR_TEXT_MUTED)
    val_nodes = font_stats_bold.render(str(stats["visited"]), True, COLOR_TEXT)
    win.blit(lbl_nodes, (815, 698))
    win.blit(val_nodes, (915, 698))

    lbl_time = font_stats.render("Thời gian: ", True, COLOR_TEXT_MUTED)
    val_time = font_stats_bold.render(f"{stats['time']:.1f} ms", True, COLOR_TEXT)
    win.blit(lbl_time, (1000, 698))
    win.blit(val_time, (1080, 698))

    # Chi phí di chuyển
    lbl_cost = font_stats.render("Tổng chi phí: ", True, COLOR_TEXT_MUTED)
    val_cost = font_stats_bold.render(f"{stats['cost']} đv", True, COLOR_TEXT)
    win.blit(lbl_cost, (815, 720))
    win.blit(val_cost, (915, 720))

    lbl_len = font_stats.render("Độ dài: ", True, COLOR_TEXT_MUTED)
    val_len = font_stats_bold.render(f"{stats['length']} ô", True, COLOR_TEXT)
    win.blit(lbl_len, (1000, 720))
    win.blit(val_len, (1080, 720))


def draw_legend(win, font_stats):
    """Vẽ chú giải ký hiệu màu sắc của bản đồ xuống phía dưới lưới"""
    legend_items = [
        ("Bắt đầu", COLOR_START),
        ("Đích", COLOR_END),
        ("Tường", COLOR_BARRIER),
        ("Đầm lầy (x5)", COLOR_MUD),
        ("Vùng nước (x10)", COLOR_WATER),
        ("Chờ duyệt", COLOR_OPEN),
        ("Đã duyệt", COLOR_CLOSED),
        ("Đường đi", COLOR_PATH)
    ]
    
    start_x = 30
    y_pos = 768
    spacing = 100
    
    for idx, (label, color) in enumerate(legend_items):
        x_pos = start_x + idx * spacing
        # Vẽ ô màu chú giải nhỏ
        pygame.draw.rect(win, color, (x_pos, y_pos, 14, 14), border_radius=2)
        pygame.draw.rect(win, COLOR_BORDER, (x_pos, y_pos, 14, 14), width=1, border_radius=2)
        
        # Vẽ chữ bên cạnh ô màu
        lbl_surface = font_stats.render(label, True, COLOR_TEXT_MUTED)
        win.blit(lbl_surface, (x_pos + 20, y_pos - 1))


def draw_window(win, grid, buttons, state, stats, font_title, font_subtitle, font_section, font_btn, font_stats, font_stats_bold):
    """Vẽ toàn bộ giao diện chương trình"""
    win.fill(COLOR_BG)

    # 1. Vẽ Grid
    # Vẽ nền lưới
    pygame.draw.rect(win, COLOR_GRID_LINE, (GRID_OFFSET_X, GRID_OFFSET_Y, GRID_SIZE, GRID_SIZE))
    for row in grid:
        for node in row:
            node.draw(win)
    draw_grid_lines(win)

    # 2. Vẽ Chú giải dưới Grid
    draw_legend(win, font_stats)

    # 3. Vẽ Sidebar & Các nhãn
    draw_sidebar_labels(win, font_title, font_subtitle, font_section)

    # 4. Vẽ Hộp Thống kê
    draw_stats_box(win, font_stats, font_stats_bold, stats, state)

    # 5. Vẽ các nút bấm điều khiển
    for btn in buttons:
        btn.draw(win, font_btn)

    pygame.display.update()


def clear_path_keep_walls(grid):
    """Xóa lịch sử chạy thuật toán nhưng giữ nguyên tường và các ô trọng số"""
    for row in grid:
        for node in row:
            if node.color in (COLOR_CLOSED, COLOR_OPEN, COLOR_PATH):
                # Khôi phục màu tương ứng với chi phí ban đầu
                if node.is_mud():
                    node.color = COLOR_MUD
                elif node.is_water():
                    node.color = COLOR_WATER
                else:
                    node.color = COLOR_EMPTY
            node.parent = None


def main():
    pygame.init()
    win = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Hệ Thống Tìm Đường Thông Minh - Bản Đồ Giả Lập")
    clock = pygame.time.Clock()

    # Load Fonts
    font_title = pygame.font.SysFont(FONT_FAMILY, 22, bold=True)
    font_subtitle = pygame.font.SysFont(FONT_FAMILY, 13, italic=True)
    font_section = pygame.font.SysFont(FONT_FAMILY, 15, bold=True)
    font_btn = pygame.font.SysFont(FONT_FAMILY, 13, bold=True)
    font_stats = pygame.font.SysFont(FONT_FAMILY, 14)
    font_stats_bold = pygame.font.SysFont(FONT_FAMILY, 14, bold=True)

    # Khởi tạo Grid bản đồ
    grid = make_grid(ROWS, COLS, GRID_SIZE)
    node_size = GRID_SIZE // ROWS

    start_node = None
    end_node = None

    # Khởi tạo các nút điều khiển trong Sidebar
    buttons = [
        # Nút chọn Thuật toán (Category: 'algo')
        Button(800, 155, 170, 35, "A* (Tối ưu nhất)", "astar", "algo"),
        Button(980, 155, 170, 35, "Dijkstra (Trọng số)", "dijkstra", "algo"),
        Button(800, 198, 170, 35, "BFS (Chiều rộng)", "bfs", "algo"),
        Button(980, 198, 170, 35, "DFS (Chiều sâu)", "dfs", "algo"),
        Button(800, 241, 350, 35, "Greedy Best-First (Tham lam)", "greedy", "algo"),

        # Nút chọn cọ vẽ địa hình (Category: 'brush')
        Button(800, 320, 110, 35, "Tường (Barrier)", "barrier", "brush"),
        Button(920, 320, 110, 35, "Bùn (Cost=5)", "mud", "brush"),
        Button(1040, 320, 110, 35, "Nước (Cost=10)", "water", "brush"),

        # Nút chọn tốc độ mô phỏng (Category: 'speed')
        Button(800, 405, 110, 35, "Nhanh", "fast", "speed"),
        Button(920, 405, 110, 35, "Vừa", "medium", "speed"),
        Button(1040, 405, 110, 35, "Chậm", "slow", "speed"),

        # Nút hành động điều khiển chạy (Category: 'action')
        Button(800, 490, 350, 45, "CHẠY TÌM ĐƯỜNG", "run", "action", color=(21, 128, 61)), # Xanh lá đậm
        Button(800, 545, 170, 35, "Tạo Mê Cung DFS", "maze", "action"),
        Button(980, 545, 170, 35, "Xóa Đường Đi", "clear_path", "action"),
        Button(800, 590, 350, 35, "Reset Bản Đồ", "reset", "action"),
    ]

    # Cài đặt trạng thái mặc định ban đầu
    active_algo = "astar"
    active_brush = "barrier"
    active_speed = "fast"
    state = "idle"  # "idle", "pathfinding", "maze_generating", "completed", "no_path"

    # Đồng bộ giao diện nút bấm active ban đầu
    for btn in buttons:
        if btn.category == 'algo' and btn.action_val == active_algo:
            btn.is_active = True
        elif btn.category == 'brush' and btn.action_val == active_brush:
            btn.is_active = True
        elif btn.category == 'speed' and btn.action_val == active_speed:
            btn.is_active = True

    # Biến lưu trữ thống kê kết quả
    stats = {
        "visited": 0,
        "time": 0.0,
        "cost": 0,
        "length": 0
    }

    # Các luồng generator phục vụ animation vẽ từng bước
    pathfinding_generator = None
    maze_generator = None
    search_start_time = 0.0

    frame_count = 0
    running = True

    while running:
        frame_count += 1
        mouse_pos = pygame.mouse.get_pos()

        # Cập nhật trạng thái hover cho các nút bấm
        for btn in buttons:
            btn.check_hover(mouse_pos)

        # Xử lý sự kiện bàn phím/chuột
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # Ngăn cản thao tác chỉnh sửa bản đồ khi thuật toán đang chạy hoặc đang vẽ mê cung
            if state in ("pathfinding", "maze_generating"):
                # Người dùng có thể nhấn phím Escape để hủy nhanh tiến trình đang chạy
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    state = "idle"
                    pathfinding_generator = None
                    maze_generator = None
                continue

            # Nhấp chuột trái
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    # Kiểm tra click vào các nút trên sidebar
                    button_clicked = False
                    for btn in buttons:
                        if btn.click(mouse_pos):
                            button_clicked = True
                            
                            # Xử lý nút thuật toán
                            if btn.category == 'algo':
                                active_algo = btn.action_val
                                for b in buttons:
                                    if b.category == 'algo':
                                        b.is_active = (b.action_val == active_algo)
                                        
                            # Xử lý nút cọ vẽ
                            elif btn.category == 'brush':
                                active_brush = btn.action_val
                                for b in buttons:
                                    if b.category == 'brush':
                                        b.is_active = (b.action_val == active_brush)
                                        
                            # Xử lý nút tốc độ
                            elif btn.category == 'speed':
                                active_speed = btn.action_val
                                for b in buttons:
                                    if b.category == 'speed':
                                        b.is_active = (b.action_val == active_speed)
                                        
                            # Xử lý nút hành động
                            elif btn.category == 'action':
                                if btn.action_val == "run":
                                    if not start_node or not end_node:
                                        # Chưa đặt điểm bắt đầu/kết thúc
                                        continue
                                    
                                    clear_path_keep_walls(grid)
                                    
                                    # Cập nhật các ô lân cận
                                    for row in grid:
                                        for node in row:
                                            node.update_neighbors(grid)
                                            
                                    # Lựa chọn thuật toán
                                    draw_cb = lambda: draw_window(win, grid, buttons, state, stats, font_title, font_subtitle, font_section, font_btn, font_stats, font_stats_bold)
                                    if active_algo == "astar":
                                        pathfinding_generator = a_star(grid, start_node, end_node, draw_cb)
                                    elif active_algo == "dijkstra":
                                        pathfinding_generator = dijkstra(grid, start_node, end_node, draw_cb)
                                    elif active_algo == "bfs":
                                        pathfinding_generator = bfs(grid, start_node, end_node, draw_cb)
                                    elif active_algo == "dfs":
                                        pathfinding_generator = dfs(grid, start_node, end_node, draw_cb)
                                    elif active_algo == "greedy":
                                        pathfinding_generator = greedy_bfs(grid, start_node, end_node, draw_cb)
                                        
                                    state = "pathfinding"
                                    stats = {"visited": 0, "time": 0.0, "cost": 0, "length": 0}
                                    search_start_time = time.perf_counter()
                                    
                                elif btn.action_val == "maze":
                                    clear_path_keep_walls(grid)
                                    draw_cb = lambda: draw_window(win, grid, buttons, state, stats, font_title, font_subtitle, font_section, font_btn, font_stats, font_stats_bold)
                                    maze_generator = generate_maze_dfs(grid, draw_cb)
                                    state = "maze_generating"
                                    start_node = None
                                    end_node = None
                                    
                                elif btn.action_val == "clear_path":
                                    clear_path_keep_walls(grid)
                                    state = "idle"
                                    stats = {"visited": 0, "time": 0.0, "cost": 0, "length": 0}
                                    
                                elif btn.action_val == "reset":
                                    for row in grid:
                                        for node in row:
                                            node.reset()
                                    start_node = None
                                    end_node = None
                                    state = "idle"
                                    stats = {"visited": 0, "time": 0.0, "cost": 0, "length": 0}
                                    
                            break

                    # Nếu không nhấp vào nút, kiểm tra nhấp vào lưới
                    if not button_clicked:
                        x, y = mouse_pos
                        if GRID_OFFSET_X <= x < GRID_OFFSET_X + GRID_SIZE and GRID_OFFSET_Y <= y < GRID_OFFSET_Y + GRID_SIZE:
                            col = (x - GRID_OFFSET_X) // node_size
                            row = (y - GRID_OFFSET_Y) // node_size
                            node = grid[row][col]

                            # Thiết lập điểm xuất phát
                            if not start_node and node != end_node:
                                start_node = node
                                node.make_start()
                            # Thiết lập điểm kết thúc
                            elif not end_node and node != start_node:
                                end_node = node
                                node.make_end()
                            # Nếu đã có cả hai, nhấp chuột trái để vẽ địa hình được chọn
                            elif node != start_node and node != end_node:
                                if active_brush == "barrier":
                                    node.make_barrier()
                                elif active_brush == "mud":
                                    node.make_mud()
                                elif active_brush == "water":
                                    node.make_water()

            # Nhấp chuột phải (Reset/Xóa ô)
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 3:
                    x, y = mouse_pos
                    if GRID_OFFSET_X <= x < GRID_OFFSET_X + GRID_SIZE and GRID_OFFSET_Y <= y < GRID_OFFSET_Y + GRID_SIZE:
                        col = (x - GRID_OFFSET_X) // node_size
                        row = (y - GRID_OFFSET_Y) // node_size
                        node = grid[row][col]
                        
                        if node == start_node:
                            start_node = None
                        elif node == end_node:
                            end_node = None
                        
                        node.reset()

        # Xử lý kéo thả chuột để vẽ (khi giữ chuột trái/phải di chuyển trên lưới)
        if state not in ("pathfinding", "maze_generating"):
            left_pressed, _, right_pressed = pygame.mouse.get_pressed()
            x, y = mouse_pos
            if GRID_OFFSET_X <= x < GRID_OFFSET_X + GRID_SIZE and GRID_OFFSET_Y <= y < GRID_OFFSET_Y + GRID_SIZE:
                col = (x - GRID_OFFSET_X) // node_size
                row = (y - GRID_OFFSET_Y) // node_size
                node = grid[row][col]
                
                if left_pressed:
                    # Đảm bảo không đè lên start/end trong lúc vẽ kéo thả
                    if node != start_node and node != end_node and start_node is not None and end_node is not None:
                        if active_brush == "barrier":
                            node.make_barrier()
                        elif active_brush == "mud":
                            node.make_mud()
                        elif active_brush == "water":
                            node.make_water()
                elif right_pressed:
                    if node == start_node:
                        start_node = None
                    elif node == end_node:
                        end_node = None
                    node.reset()

        # Thực thi logic tìm đường từng bước (để tạo hoạt ảnh mượt)
        if state == "pathfinding" and pathfinding_generator:
            should_step = False
            steps_per_frame = 1

            if active_speed == "fast":
                steps_per_frame = 20
                should_step = True
            elif active_speed == "medium":
                steps_per_frame = 3
                should_step = True
            elif active_speed == "slow":
                steps_per_frame = 1
                # Chỉ chạy 1 bước mỗi 6 khung hình (~10 FPS) để dễ nhìn
                if frame_count % 6 == 0:
                    should_step = True

            if should_step:
                try:
                    for _ in range(steps_per_frame):
                        next(pathfinding_generator)
                except StopIteration as e:
                    # Lấy kết quả từ lệnh return của Generator
                    success, visited_cnt, path_result = e.value
                    path_len, total_cost = path_result
                    
                    state = "completed" if success else "no_path"
                    pathfinding_generator = None
                    
                    # Cập nhật bảng thống kê
                    stats["visited"] = visited_cnt
                    stats["length"] = path_len
                    stats["cost"] = total_cost
                    stats["time"] = (time.perf_counter() - search_start_time) * 1000

        # Thực thi sinh mê cung tự động từng bước
        elif state == "maze_generating" and maze_generator:
            try:
                # Chạy 3 bước mỗi frame cho quá trình sinh mê cung nhanh hơn
                for _ in range(3):
                    next(maze_generator)
            except StopIteration:
                state = "idle"
                maze_generator = None
                
                # Tìm lại xem vị trí Start và End được sinh mặc định nằm ở ô nào để lưu tham chiếu
                for row in grid:
                    for node in row:
                        if node.is_start():
                            start_node = node
                        elif node.is_end():
                            end_node = node

        # Vẽ lại màn hình ứng dụng
        draw_window(
            win, grid, buttons, state, stats,
            font_title, font_subtitle, font_section, font_btn, font_stats, font_stats_bold
        )
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
