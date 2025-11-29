import pygame
import sys
from game.puzzle_game import PuzzleGame
from game.puzzle_solver import solve_bfs, solve_dfs
from ui.screens import GameScreen
from utils.constants import *


def animate_solution(game, screen, game_screen, solution_path, solver_type):
    game.is_animating = True
    
    for state in solution_path:
        game.apply_board_state(state.board)
        
        screen.fill(COLOR_BACKGROUND)
        game_screen.render(screen, game)
        pygame.display.flip()
        
        pygame.time.delay(SOLVER_DELAY_MS)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
    
    game.is_animating = False


def main():
    pygame.init()
    
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Sliding Puzzle Game")
    
    clock = pygame.time.Clock()
    
    initial_board = TEST_MEDIUM_3x3
    goal_board = GOAL_3x3
    grid_size = 3
    
    game = PuzzleGame(initial_board, goal_board)
    game_screen = GameScreen(WINDOW_WIDTH, WINDOW_HEIGHT, grid_size)
    
    running = True
    
    while running:
        mouse_pos = pygame.mouse.get_pos()
        game_screen.update_hover(mouse_pos)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    action, data = game_screen.handle_click(mouse_pos, game)
                    
                    if action == 'tile_click' and not game.is_animating:
                        row, col = data
                        game.handle_tile_click(row, col)
                        game_screen.clear_solver_result()
                    
                    elif action == 'solve_bfs' and not game.is_animating:
                        print("[SOLVER] Running BFS solver...")
                        result = solve_bfs(game.current_board, game.goal_board)
                        
                        if result:
                            print(f"[SOLVER] BFS Solution Found!")
                            print(f"[SOLVER] Steps: {result['steps']}")
                            print(f"[SOLVER] Time: {result['time_taken']:.3f}s")
                            print(f"[SOLVER] Nodes Explored: {result['nodes_explored']}")
                            
                            game_screen.set_solver_result(result, "BFS")
                            animate_solution(game, screen, game_screen, result['solution_path'], "BFS")
                        else:
                            print("[SOLVER] No solution found!")
                    
                    elif action == 'solve_dfs' and not game.is_animating:
                        print("[SOLVER] Running DFS solver...")
                        result = solve_dfs(game.current_board, game.goal_board)
                        
                        if result:
                            print(f"[SOLVER] DFS Solution Found!")
                            print(f"[SOLVER] Steps: {result['steps']}")
                            print(f"[SOLVER] Time: {result['time_taken']:.3f}s")
                            print(f"[SOLVER] Nodes Explored: {result['nodes_explored']}")
                            
                            game_screen.set_solver_result(result, "DFS")
                            animate_solution(game, screen, game_screen, result['solution_path'], "DFS")
                        else:
                            print("[SOLVER] No solution found!")
                    
                    elif action == 'reset':
                        game.reset()
                        game_screen.clear_solver_result()
                        print("[GAME] Board reset to initial state")
        
        game_screen.render(screen, game)
        pygame.display.flip()
        clock.tick(FPS)
    
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
