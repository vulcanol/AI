# maze.py
import random
import time

def generate_maze_dfs(grid, draw_callback):
    """
    Tạo mê cung ngẫu nhiên bằng thuật toán DFS (Depth-First Search) Backtracking.
    Đi từng bước 2 ô để tạo các bức tường ngăn cách dày 1 ô.
    """
    rows = len(grid)
    cols = len(grid[0])

    # Bước 1: Biến tất cả các ô thành Tường (Barrier)
    for row in grid:
        for node in row:
            node.make_barrier()
            
    draw_callback()
    time.sleep(0.1)

    # Khởi tạo Stack và tập hợp các ô đã duyệt
    # Ta chỉ duyệt các ô ở vị trí lẻ (1, 3, 5...) để chừa chỗ cho tường ở các ô chẵn (0, 2, 4...)
    start_row, start_col = 1, 1
    grid[start_row][start_col].reset()  # Ô bắt đầu là ô trống
    
    stack = [(start_row, start_col)]
    visited = {(start_row, start_col)}

    while stack:
        r, c = stack[-1]
        
        # Tìm các ô lân cận hợp lệ (cách 2 ô) chưa được duyệt
        neighbors = []
        directions = [(-2, 0), (2, 0), (0, -2), (0, 2)]
        
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 < nr < rows - 1 and 0 < nc < cols - 1:
                if (nr, nc) not in visited:
                    neighbors.append((nr, nc, dr, dc))
                    
        if neighbors:
            # Chọn ngẫu nhiên một hướng đi tiếp
            next_r, next_c, dr, dc = random.choice(neighbors)
            
            # Phá tường ô ở giữa và ô đích
            grid[r + dr // 2][c + dc // 2].reset()
            grid[next_r][next_c].reset()
            
            visited.add((next_r, next_c))
            stack.append((next_r, next_c))
            
            # Trực quan quá trình sinh mê cung
            yield True
        else:
            stack.pop()
            
    # Thêm điểm Start và End mặc định ở 2 góc
    grid[1][1].make_start()
    grid[rows - 2][cols - 2].make_end()
    
    yield True
