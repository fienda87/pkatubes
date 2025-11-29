#!/usr/bin/env python3
"""
Visual test for Solver Info Panel
Run this to see the panel display for 3 seconds
"""
import sys
sys.path.insert(0, 'sliding_puzzle')

import pygame
from game.puzzle_solver import solve_bfs, solve_dfs
from ui.components import SolverInfoPanel
from utils.constants import TEST_MEDIUM_3x3, GOAL_3x3, WINDOW_WIDTH, WINDOW_HEIGHT, COLOR_BACKGROUND


def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Solver Info Panel Visual Test")
    
    panel = SolverInfoPanel()
    
    print("Running BFS solver...")
    result = solve_bfs(TEST_MEDIUM_3x3, GOAL_3x3)
    
    print(f"\n{result['solver_type']} SOLUTION FOUND!")
    print(f"- Time: {result['time_taken']:.3f}s")
    print(f"- Steps: {result['steps']} moves")
    print(f"- Nodes Explored: {result['nodes_explored']:,}")
    print(f"- Memory Used: {result['memory_used']}")
    print(f"- Path: {' → '.join(result['moves'])}")
    print(f"- Optimality: {'OPTIMAL' if result['optimality'] == 'optimal' else 'Non-optimal'}")
    
    panel.show(result)
    
    print("\nDisplaying panel for 5 seconds...")
    print("Click the Close button or wait to exit")
    
    clock = pygame.time.Clock()
    running = True
    start_time = pygame.time.get_ticks()
    
    while running:
        mouse_pos = pygame.mouse.get_pos()
        panel.update_hover(mouse_pos)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if panel.handle_click(mouse_pos):
                    print("Close button clicked!")
                    running = False
        
        elapsed = pygame.time.get_ticks() - start_time
        if elapsed > 5000:
            running = False
        
        screen.fill(COLOR_BACKGROUND)
        panel.render(screen)
        pygame.display.flip()
        clock.tick(60)
    
    print("Visual test completed!")
    pygame.quit()


if __name__ == "__main__":
    main()
