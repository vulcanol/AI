# algorithms.py
from queue import PriorityQueue
import collections
import time


def h_score(p1, p2):
    """Hàm Heuristic ước lượng khoảng cách Manhattan giữa 2 điểm (hỗ trợ di chuyển 4 hướng)"""
    x1, y1 = p1
    x2, y2 = p2
    return abs(x1 - x2) + abs(y1 - y2)


def reconstruct_path(came_from, end, draw_callback, start):
    """
    Truy vết đường đi từ đích về điểm bắt đầu và tô màu các ô thuộc đường đi.
    Trả về: (số ô đi qua không tính start/end, tổng chi phí toàn bộ đường đi)
    """
    path_nodes = []
    total_cost = 0
    current = end

    # Đi ngược từ end → start qua came_from, tính cost và vẽ cùng lúc
    while current in came_from:
        total_cost += current.cost
        current = came_from[current]
        if current != start:
            current.make_path()
            path_nodes.append(current)
            draw_callback()
            time.sleep(0.008)

    # Cộng thêm chi phí ô end (điểm đích)
    total_cost += end.cost

    return len(path_nodes), total_cost


def a_star(grid, start, end, draw_callback):
    """
    Thuật toán A* (A-Star): Kết hợp chi phí thực tế g(n) và ước lượng heuristic h(n).
    Trả về: (found: bool, visited_count: int, (path_length: int, total_cost: int))
    """
    count = 0
    open_set = PriorityQueue()
    open_set.put((0, count, start))

    came_from = {}

    # g_score: Chi phí thực tế đi từ start đến nút hiện tại
    g_score = {node: float("inf") for row in grid for node in row}
    g_score[start] = 0

    # f_score = g_score + h_score
    f_score = {node: float("inf") for row in grid for node in row}
    f_score[start] = h_score(start.get_pos(), end.get_pos())

    # Tập băm để kiểm tra nhanh xem nút có trong open_set không
    open_set_hash = {start}

    visited_count = 0  # Số ô thực sự đã được duyệt (pop ra khỏi queue)

    while not open_set.empty():
        current = open_set.get()[2]
        open_set_hash.discard(current)
        visited_count += 1

        # Đã tới đích → truy vết và trả về kết quả
        if current == end:
            path_len, total_cost = reconstruct_path(came_from, end, draw_callback, start)
            return True, visited_count, (path_len, total_cost)

        for neighbor in current.neighbors:
            # Chi phí di chuyển mới = chi phí tới current + trọng số ô neighbor
            temp_g = g_score[current] + neighbor.cost

            if temp_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = temp_g
                f_score[neighbor] = temp_g + h_score(neighbor.get_pos(), end.get_pos())

                if neighbor not in open_set_hash:
                    count += 1
                    open_set.put((f_score[neighbor], count, neighbor))
                    open_set_hash.add(neighbor)
                    neighbor.make_queued()

        yield  # Trả quyền điều khiển về GUI để vẽ từng bước

        if current != start:
            current.make_visited()

    return False, visited_count, (0, 0)


def bfs(grid, start, end, draw_callback):
    """
    Thuật toán Breadth-First Search (BFS): Tìm kiếm theo chiều rộng.
    Tìm đường đi ngắn nhất trên bản đồ không có trọng số.
    Trả về: (found: bool, visited_count: int, (path_length: int, total_cost: int))
    """
    queue = collections.deque([start])
    came_from = {}
    visited = {start}
    visited_count = 0

    while queue:
        current = queue.popleft()
        visited_count += 1

        if current == end:
            path_len, total_cost = reconstruct_path(came_from, end, draw_callback, start)
            return True, visited_count, (path_len, total_cost)

        for neighbor in current.neighbors:
            if neighbor not in visited:
                came_from[neighbor] = current
                visited.add(neighbor)
                queue.append(neighbor)
                neighbor.make_queued()

        yield

        if current != start:
            current.make_visited()

    return False, visited_count, (0, 0)


def dfs(grid, start, end, draw_callback):
    """
    Thuật toán Depth-First Search (DFS): Tìm kiếm theo chiều sâu.
    Không đảm bảo tìm được đường đi ngắn nhất.
    Trả về: (found: bool, visited_count: int, (path_length: int, total_cost: int))
    """
    stack = [start]
    came_from = {}
    visited = {start}
    visited_count = 0

    while stack:
        current = stack.pop()
        visited_count += 1

        if current == end:
            path_len, total_cost = reconstruct_path(came_from, end, draw_callback, start)
            return True, visited_count, (path_len, total_cost)

        for neighbor in current.neighbors:
            if neighbor not in visited:
                came_from[neighbor] = current
                visited.add(neighbor)
                stack.append(neighbor)
                neighbor.make_queued()

        yield

        if current != start:
            current.make_visited()

    return False, visited_count, (0, 0)
