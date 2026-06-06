# node.py
import pygame
from constants import (
    COLOR_EMPTY, COLOR_BARRIER, COLOR_START, COLOR_END,
    COLOR_MUD, COLOR_WATER, COLOR_CLOSED, COLOR_OPEN, COLOR_PATH,
    DEFAULT_COST, MUD_COST, WATER_COST, GRID_OFFSET_X, GRID_OFFSET_Y
)

class Node:
    def __init__(self, row, col, size):
        self.row = row
        self.col = col
        self.size = size
        
        # Tọa độ pixel để vẽ trên cửa sổ Pygame
        self.x = col * size + GRID_OFFSET_X
        self.y = row * size + GRID_OFFSET_Y
        
        self.color = COLOR_EMPTY
        self.cost = DEFAULT_COST
        self.neighbors = []
        self.parent = None

    def get_pos(self):
        return self.row, self.col

    # Các hàm kiểm tra trạng thái của ô
    def is_empty(self):
        return self.color == COLOR_EMPTY and self.cost == DEFAULT_COST

    def is_barrier(self):
        return self.color == COLOR_BARRIER

    def is_start(self):
        return self.color == COLOR_START

    def is_end(self):
        return self.color == COLOR_END

    def is_mud(self):
        return self.cost == MUD_COST

    def is_water(self):
        return self.cost == WATER_COST

    def is_visited(self):
        return self.color == COLOR_CLOSED

    def is_queued(self):
        return self.color == COLOR_OPEN

    # Các hàm thiết lập trạng thái ô
    def make_start(self):
        self.color = COLOR_START
        self.cost = DEFAULT_COST

    def make_end(self):
        self.color = COLOR_END
        self.cost = DEFAULT_COST

    def make_barrier(self):
        self.color = COLOR_BARRIER
        self.cost = float('inf')

    def make_mud(self):
        self.color = COLOR_MUD
        self.cost = MUD_COST

    def make_water(self):
        self.color = COLOR_WATER
        self.cost = WATER_COST

    def make_visited(self):
        # Giữ nguyên màu bắt đầu/kết thúc/địa hình đặc biệt, chỉ đổi màu ô trống/đang duyệt sang màu đã duyệt
        if self.color not in (COLOR_START, COLOR_END):
            self.color = COLOR_CLOSED

    def make_queued(self):
        if self.color not in (COLOR_START, COLOR_END, COLOR_CLOSED):
            self.color = COLOR_OPEN

    def make_path(self):
        if self.color not in (COLOR_START, COLOR_END):
            self.color = COLOR_PATH

    def reset(self):
        self.color = COLOR_EMPTY
        self.cost = DEFAULT_COST
        self.parent = None

    def draw(self, win):
        """Vẽ ô lên màn hình"""
        # Vẽ phần thân ô
        pygame.draw.rect(win, self.color, (self.x, self.y, self.size, self.size))

    def update_neighbors(self, grid):
        """Cập nhật các ô hàng xóm lân cận (4 hướng)"""
        self.neighbors = []
        total_rows = len(grid)
        total_cols = len(grid[0])

        # Đi xuống (row + 1)
        if self.row < total_rows - 1 and not grid[self.row + 1][self.col].is_barrier():
            self.neighbors.append(grid[self.row + 1][self.col])

        # Đi lên (row - 1)
        if self.row > 0 and not grid[self.row - 1][self.col].is_barrier():
            self.neighbors.append(grid[self.row - 1][self.col])

        # Đi sang phải (col + 1)
        if self.col < total_cols - 1 and not grid[self.row][self.col + 1].is_barrier():
            self.neighbors.append(grid[self.row][self.col + 1])

        # Đi sang trái (col - 1)
        if self.col > 0 and not grid[self.row][self.col - 1].is_barrier():
            self.neighbors.append(grid[self.row][self.col - 1])

    def __lt__(self, other):
        # Hàm so sánh cần thiết cho PriorityQueue trong thuật toán A* và Dijkstra
        return False
