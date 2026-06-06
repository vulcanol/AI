# algorithms.py
from queue import PriorityQueue
import collections
import time

def h_score(p1, p2):
    """Hàm Heuristic ước lượng khoảng cách Manhattan giữa 2 điểm (hỗ trợ di chuyển 4 hướng)"""
    x1, y1 = p1
    x2, y2 = p2
    return abs(x1 - x2) + abs(y1 - y2)

def reconstruct_path(came_from, current, draw_callback, start):
    """Truy vết đường đi từ kết thúc về bắt đầu và đổi màu các ô thuộc đường đi.
    Trả về: (số ô đi qua, tổng chi phí di chuyển)
    """
    path_nodes = []
    total_cost = 0
    temp_curr = current
    
    # Tính chi phí di chuyển trước
    while temp_curr in came_from:
        total_cost += temp_curr.cost
        temp_curr = came_from[temp_curr]
        
    # Vẽ động đường đi
    while current in came_from:
        current = came_from[current]
        if current != start:
            current.make_path()
            path_nodes.append(current)
            draw_callback()
            time.sleep(0.008)
            
    return len(path_nodes), total_cost

def a_star(grid, start, end, draw_callback):
    """
    Thuật toán A* (A-Star): Kết hợp chi phí thực tế g(n) và ước lượng h(n).
    Trả về: True nếu tìm thấy đường, kèm theo số lượng nút đã duyệt và kết quả đường đi (length, cost).
    """
    count = 0
    open_set = PriorityQueue()
    # open_set lưu: (f_score, count, node)
    open_set.put((0, count, start))
    
    came_from = {}
    
    # g_score: Chi phí thực tế đi từ start đến nút hiện tại
    g_score = {node: float('inf') for row in grid for node in row}
    g_score[start] = 0
    
    # f_score = g_score + h_score
    f_score = {node: float('inf') for row in grid for node in row}
    f_score[start] = h_score(start.get_pos(), end.get_pos())
    
    # Tập băm để kiểm tra nhanh một phần tử có trong open_set hay không
    open_set_hash = {start}
    
    visited_count = 0

    while not open_set.empty():
        current = open_set.get()[2]
        open_set_hash.remove(current)
        
        # Nếu đã tới đích, vẽ đường đi và kết thúc
        if current == end:
            path_len, total_cost = reconstruct_path(came_from, end, draw_callback, start)
            return True, visited_count, (path_len, total_cost)

        for neighbor in current.neighbors:
            # Chi phí mới = chi phí tới current + trọng số di chuyển vào neighbor
            temp_g_score = g_score[current] + neighbor.cost
            
            if temp_g_score < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = temp_g_score
                f_score[neighbor] = temp_g_score + h_score(neighbor.get_pos(), end.get_pos())
                
                if neighbor not in open_set_hash:
                    count += 1
                    open_set.put((f_score[neighbor], count, neighbor))
                    open_set_hash.add(neighbor)
                    neighbor.make_queued()
                    visited_count += 1
        
        yield True # Yield trả về quyền điều khiển cho GUI vẽ từng bước
        
        if current != start:
            current.make_visited()

    return False, visited_count, (0, 0)

def dijkstra(grid, start, end, draw_callback):
    """
    Thuật toán Dijkstra: Duyệt dựa trên chi phí đường đi thực tế thấp nhất g(n).
    Đảm bảo đường đi ngắn nhất ngay cả trên lưới có trọng số.
    """
    count = 0
    open_set = PriorityQueue()
    open_set.put((0, count, start))
    
    came_from = {}
    
    g_score = {node: float('inf') for row in grid for node in row}
    g_score[start] = 0
    
    open_set_hash = {start}
    visited_count = 0

    while not open_set.empty():
        current = open_set.get()[2]
        open_set_hash.remove(current)
        
        if current == end:
            path_len, total_cost = reconstruct_path(came_from, end, draw_callback, start)
            return True, visited_count, (path_len, total_cost)

        for neighbor in current.neighbors:
            temp_g_score = g_score[current] + neighbor.cost
            
            if temp_g_score < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = temp_g_score
                
                if neighbor not in open_set_hash:
                    count += 1
                    open_set.put((g_score[neighbor], count, neighbor))
                    open_set_hash.add(neighbor)
                    neighbor.make_queued()
                    visited_count += 1
                    
        yield True
        
        if current != start:
            current.make_visited()

    return False, visited_count, (0, 0)

def bfs(grid, start, end, draw_callback):
    """
    Thuật toán Breadth-First Search (BFS): Tìm kiếm theo chiều rộng (Queue).
    Tìm đường đi ngắn nhất trên bản đồ không có trọng số (coi mọi ô chi phí bằng nhau).
    """
    queue = collections.deque([start])
    came_from = {}
    visited = {start}
    visited_count = 0

    while queue:
        current = queue.popleft()
        
        if current == end:
            path_len, total_cost = reconstruct_path(came_from, end, draw_callback, start)
            return True, visited_count, (path_len, total_cost)
            
        for neighbor in current.neighbors:
            if neighbor not in visited:
                came_from[neighbor] = current
                visited.add(neighbor)
                queue.append(neighbor)
                neighbor.make_queued()
                visited_count += 1
                
        yield True
        
        if current != start:
            current.make_visited()

    return False, visited_count, (0, 0)

def dfs(grid, start, end, draw_callback):
    """
    Thuật toán Depth-First Search (DFS): Tìm kiếm theo chiều sâu (Stack).
    Không đảm bảo đường đi ngắn nhất.
    """
    stack = [start]
    came_from = {}
    visited = {start}
    visited_count = 0

    while stack:
        current = stack.pop()
        
        if current == end:
            path_len, total_cost = reconstruct_path(came_from, end, draw_callback, start)
            return True, visited_count, (path_len, total_cost)
            
        for neighbor in current.neighbors:
            if neighbor not in visited:
                came_from[neighbor] = current
                visited.add(neighbor)
                stack.append(neighbor)
                neighbor.make_queued()
                visited_count += 1
                
        yield True
        
        if current != start:
            current.make_visited()

    return False, visited_count, (0, 0)

def greedy_bfs(grid, start, end, draw_callback):
    """
    Thuật toán Greedy Best-First Search: Đi theo hướng ô gần đích nhất dựa theo h_score.
    Rất nhanh nhưng không đảm bảo đường đi tối ưu nhất.
    """
    count = 0
    open_set = PriorityQueue()
    open_set.put((h_score(start.get_pos(), end.get_pos()), count, start))
    
    came_from = {}
    visited = {start}
    visited_count = 0

    while not open_set.empty():
        current = open_set.get()[2]
        
        if current == end:
            path_len, total_cost = reconstruct_path(came_from, end, draw_callback, start)
            return True, visited_count, (path_len, total_cost)

        for neighbor in current.neighbors:
            if neighbor not in visited:
                came_from[neighbor] = current
                visited.add(neighbor)
                count += 1
                priority = h_score(neighbor.get_pos(), end.get_pos())
                open_set.put((priority, count, neighbor))
                neighbor.make_queued()
                visited_count += 1
                
        yield True
        
        if current != start:
            current.make_visited()

    return False, visited_count, (0, 0)
