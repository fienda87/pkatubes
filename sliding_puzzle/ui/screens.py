import pygame
from .components import GameBoard, UIButton, GameUI
from utils.constants import *


class GameScreen:
    def __init__(self, window_width, window_height, grid_size):
        self.window_width = window_width
        self.window_height = window_height
        self.grid_size = grid_size
        
        board_width = grid_size * TILE_SIZE + (grid_size - 1) * PADDING
        board_x = (window_width - board_width) // 2
        board_y = 100
        
        self.board = GameBoard(board_x, board_y, grid_size)
        self.ui = GameUI(window_width, window_height)
        
        button_y = board_y + grid_size * (TILE_SIZE + PADDING) + 30
        button_width = 120
        button_height = 40
        button_spacing = 15
        
        total_button_width = 3 * button_width + 2 * button_spacing
        start_x = (window_width - total_button_width) // 2
        
        self.button_solve_bfs = UIButton(start_x, button_y, button_width, button_height, "Solve BFS")
        self.button_solve_dfs = UIButton(start_x + button_width + button_spacing, button_y, 
                                         button_width, button_height, "Solve DFS")
        self.button_reset = UIButton(start_x + 2 * (button_width + button_spacing), button_y, 
                                     button_width, button_height, "Reset")
        
        self.buttons = [self.button_solve_bfs, self.button_solve_dfs, self.button_reset]
        
        self.solver_result = None
        self.solver_type = None
    
    def render(self, screen, game):
        screen.fill(COLOR_BACKGROUND)
        
        self.board.render(screen, game.current_board)
        
        for button in self.buttons:
            button.render(screen)
        
        self.ui.draw_metrics(screen, game.moves, game.get_time_elapsed())
        
        if self.solver_result:
            self.ui.draw_solver_info(screen, self.solver_result, self.solver_type)
        
        if game.is_solved():
            self.ui.draw_win_message(screen)
    
    def handle_click(self, mouse_pos, game):
        tile = self.board.get_tile_at_pos(mouse_pos[0], mouse_pos[1])
        if tile:
            return ('tile_click', tile)
        
        if self.button_solve_bfs.is_clicked(mouse_pos):
            return ('solve_bfs', None)
        
        if self.button_solve_dfs.is_clicked(mouse_pos):
            return ('solve_dfs', None)
        
        if self.button_reset.is_clicked(mouse_pos):
            return ('reset', None)
        
        return (None, None)
    
    def update_hover(self, mouse_pos):
        for button in self.buttons:
            button.update_hover(mouse_pos)
    
    def set_solver_result(self, result, solver_type):
        self.solver_result = result
        self.solver_type = solver_type
    
    def clear_solver_result(self):
        self.solver_result = None
        self.solver_type = None
