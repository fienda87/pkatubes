from collections import deque
import time
import psutil
import os
from .puzzle_state import PuzzleState


def build_solution_path(goal_state):
    path = []
    current = goal_state
    
    while current is not None:
        path.append(current)
        current = current.parent
    
    path.reverse()
    return path


def solve_bfs(initial_board, goal_board):
    process = psutil.Process(os.getpid())
    start_memory = process.memory_info().rss / 1024 / 1024
    start_time = time.time()
    
    initial_state = PuzzleState(initial_board)
    
    if initial_state.is_goal(goal_board):
        end_time = time.time()
        end_memory = process.memory_info().rss / 1024 / 1024
        return {
            'solver_type': 'BFS',
            'solution_path': [initial_state],
            'moves': [],
            'time_taken': end_time - start_time,
            'nodes_explored': 1,
            'steps': 0,
            'optimality': 'optimal',
            'memory_used': f"{end_memory - start_memory:.1f} MB",
            'success': True
        }
    
    queue = deque([initial_state])
    visited = {initial_state.get_board_tuple()}
    nodes_explored = 0
    
    while queue:
        current_state = queue.popleft()
        nodes_explored += 1
        
        if current_state.is_goal(goal_board):
            solution_path = build_solution_path(current_state)
            end_time = time.time()
            end_memory = process.memory_info().rss / 1024 / 1024
            
            moves = []
            for state in solution_path[1:]:
                if state.action:
                    moves.append(state.action)
            
            return {
                'solver_type': 'BFS',
                'solution_path': solution_path,
                'moves': moves,
                'time_taken': end_time - start_time,
                'nodes_explored': nodes_explored,
                'steps': len(moves),
                'optimality': 'optimal',
                'memory_used': f"{end_memory - start_memory:.1f} MB",
                'success': True
            }
        
        for next_state in current_state.get_possible_moves():
            state_tuple = next_state.get_board_tuple()
            if state_tuple not in visited:
                visited.add(state_tuple)
                queue.append(next_state)
    
    return {'success': False, 'error': 'No solution found'}


def solve_dfs(initial_board, goal_board, depth_limit=50):
    process = psutil.Process(os.getpid())
    start_memory = process.memory_info().rss / 1024 / 1024
    start_time = time.time()
    
    initial_state = PuzzleState(initial_board)
    
    if initial_state.is_goal(goal_board):
        end_time = time.time()
        end_memory = process.memory_info().rss / 1024 / 1024
        return {
            'solver_type': 'DFS',
            'solution_path': [initial_state],
            'moves': [],
            'time_taken': end_time - start_time,
            'nodes_explored': 1,
            'steps': 0,
            'optimality': 'non-optimal',
            'memory_used': f"{end_memory - start_memory:.1f} MB",
            'success': True
        }
    
    stack = [initial_state]
    visited = {initial_state.get_board_tuple()}
    nodes_explored = 0
    
    while stack:
        current_state = stack.pop()
        nodes_explored += 1
        
        if current_state.is_goal(goal_board):
            solution_path = build_solution_path(current_state)
            end_time = time.time()
            end_memory = process.memory_info().rss / 1024 / 1024
            
            moves = []
            for state in solution_path[1:]:
                if state.action:
                    moves.append(state.action)
            
            return {
                'solver_type': 'DFS',
                'solution_path': solution_path,
                'moves': moves,
                'time_taken': end_time - start_time,
                'nodes_explored': nodes_explored,
                'steps': len(moves),
                'optimality': 'non-optimal',
                'memory_used': f"{end_memory - start_memory:.1f} MB",
                'success': True
            }
        
        if current_state.level >= depth_limit:
            continue
        
        for next_state in current_state.get_possible_moves():
            state_tuple = next_state.get_board_tuple()
            if state_tuple not in visited:
                visited.add(state_tuple)
                stack.append(next_state)
    
    return {'success': False, 'error': 'No solution found within depth limit'}
