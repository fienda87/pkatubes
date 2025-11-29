import pygame
from utils.constants import *


class GameBoard:
    def __init__(self, x, y, grid_size):
        self.x = x
        self.y = y
        self.grid_size = grid_size
        self.tile_size = TILE_SIZE
        self.padding = PADDING
    
    def render(self, screen, board):
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                tile_value = board[i][j]
                
                tile_x = self.x + j * (self.tile_size + self.padding)
                tile_y = self.y + i * (self.tile_size + self.padding)
                
                if tile_value == 0:
                    pygame.draw.rect(screen, COLOR_BLANK, 
                                   (tile_x, tile_y, self.tile_size, self.tile_size))
                else:
                    pygame.draw.rect(screen, COLOR_TILE, 
                                   (tile_x, tile_y, self.tile_size, self.tile_size))
                    
                    font = pygame.font.SysFont(FONT_NAME, FONT_SIZE_TILE)
                    text = font.render(str(tile_value), True, COLOR_TEXT)
                    text_rect = text.get_rect(center=(tile_x + self.tile_size // 2, 
                                                       tile_y + self.tile_size // 2))
                    screen.blit(text, text_rect)
    
    def get_tile_at_pos(self, mouse_x, mouse_y):
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                tile_x = self.x + j * (self.tile_size + self.padding)
                tile_y = self.y + i * (self.tile_size + self.padding)
                
                if (tile_x <= mouse_x <= tile_x + self.tile_size and 
                    tile_y <= mouse_y <= tile_y + self.tile_size):
                    return (i, j)
        return None


class UIButton:
    def __init__(self, x, y, width, height, text, font_size=FONT_SIZE_UI):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = pygame.font.SysFont(FONT_NAME, font_size)
        self.is_hovered = False
        self.is_disabled = False
    
    def render(self, screen):
        if self.is_disabled:
            color = COLOR_BUTTON_DISABLED
        else:
            color = COLOR_BUTTON_HOVER if self.is_hovered else COLOR_BUTTON
        pygame.draw.rect(screen, color, self.rect)
        pygame.draw.rect(screen, COLOR_UI_TEXT, self.rect, 2)
        
        text_surface = self.font.render(self.text, True, COLOR_BUTTON_TEXT)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)
    
    def is_clicked(self, mouse_pos):
        if self.is_disabled:
            return False
        return self.rect.collidepoint(mouse_pos)
    
    def update_hover(self, mouse_pos):
        if self.is_disabled:
            self.is_hovered = False
        else:
            self.is_hovered = self.rect.collidepoint(mouse_pos)


class SolverInfoPanel:
    def __init__(self):
        self.is_visible = False
        self.solver_data = None
        self.close_button = None
    
    def show(self, solver_result):
        self.is_visible = True
        self.solver_data = solver_result
        
        panel_x = (WINDOW_WIDTH - PANEL_WIDTH) // 2
        panel_y = (WINDOW_HEIGHT - PANEL_HEIGHT) // 2
        button_width = 100
        button_height = 35
        button_x = panel_x + (PANEL_WIDTH - button_width) // 2
        button_y = panel_y + PANEL_HEIGHT - button_height - 15
        
        self.close_button = UIButton(button_x, button_y, button_width, button_height, "Close", 18)
    
    def hide(self):
        self.is_visible = False
        self.solver_data = None
    
    def render(self, surface):
        if not self.is_visible or not self.solver_data:
            return
        
        panel_x = (WINDOW_WIDTH - PANEL_WIDTH) // 2
        panel_y = (WINDOW_HEIGHT - PANEL_HEIGHT) // 2
        
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))
        surface.blit(overlay, (0, 0))
        
        panel_rect = pygame.Rect(panel_x, panel_y, PANEL_WIDTH, PANEL_HEIGHT)
        pygame.draw.rect(surface, COLOR_PANEL_BG, panel_rect)
        pygame.draw.rect(surface, COLOR_PANEL_BORDER, panel_rect, 3)
        
        solver_type = self.solver_data.get('solver_type', 'Unknown')
        optimality = self.solver_data.get('optimality', 'unknown')
        
        title_font = pygame.font.SysFont(FONT_NAME, 28, bold=True)
        
        if optimality == 'optimal':
            title_text = f"{solver_type} SOLUTION FOUND! ✓"
            title_color = COLOR_OPTIMAL
        else:
            title_text = f"{solver_type} SOLUTION FOUND!"
            title_color = COLOR_PANEL_TITLE
        
        title_surface = title_font.render(title_text, True, title_color)
        title_rect = title_surface.get_rect(center=(panel_x + PANEL_WIDTH // 2, panel_y + 35))
        surface.blit(title_surface, title_rect)
        
        metrics_font = pygame.font.SysFont(FONT_NAME, PANEL_TEXT_SIZE)
        bold_font = pygame.font.SysFont(FONT_NAME, PANEL_TEXT_SIZE, bold=True)
        
        content_x = panel_x + PANEL_PADDING
        content_y = panel_y + 70
        
        metrics_bg_rect = pygame.Rect(content_x, content_y, PANEL_WIDTH - 2 * PANEL_PADDING, 240)
        pygame.draw.rect(surface, (255, 255, 255), metrics_bg_rect)
        pygame.draw.rect(surface, (200, 200, 200), metrics_bg_rect, 1)
        
        y_offset = content_y + 15
        line_height = 25
        
        metrics_title = bold_font.render("Metrics:", True, COLOR_PANEL_TEXT)
        surface.blit(metrics_title, (content_x + 15, y_offset))
        y_offset += line_height + 5
        
        time_taken = self.solver_data.get('time_taken', 0)
        time_text = metrics_font.render(f"  ├─ Time Taken:      {time_taken:.3f} seconds", True, COLOR_PANEL_TEXT)
        surface.blit(time_text, (content_x + 15, y_offset))
        y_offset += line_height
        
        steps = self.solver_data.get('steps', 0)
        steps_text = metrics_font.render(f"  ├─ Steps:           {steps} moves", True, COLOR_PANEL_TEXT)
        surface.blit(steps_text, (content_x + 15, y_offset))
        y_offset += line_height
        
        nodes = self.solver_data.get('nodes_explored', 0)
        nodes_text = metrics_font.render(f"  ├─ Nodes Explored:  {nodes:,}", True, COLOR_PANEL_TEXT)
        surface.blit(nodes_text, (content_x + 15, y_offset))
        y_offset += line_height
        
        memory = self.solver_data.get('memory_used', '0.0 MB')
        memory_text = metrics_font.render(f"  ├─ Memory Used:     {memory}", True, COLOR_PANEL_TEXT)
        surface.blit(memory_text, (content_x + 15, y_offset))
        y_offset += line_height
        
        if optimality == 'optimal':
            optimal_text = metrics_font.render(f"  └─ Optimality:      ✓ OPTIMAL", True, COLOR_OPTIMAL)
        else:
            optimal_text = metrics_font.render(f"  └─ Optimality:      ✗ Non-optimal", True, COLOR_NON_OPTIMAL)
        surface.blit(optimal_text, (content_x + 15, y_offset))
        y_offset += line_height + 10
        
        path_title = bold_font.render("Solution Path:", True, COLOR_PANEL_TEXT)
        surface.blit(path_title, (content_x + 15, y_offset))
        y_offset += line_height
        
        moves = self.solver_data.get('moves', [])
        if moves:
            path_str = ' → '.join(moves)
            if len(path_str) > 50:
                path_str = path_str[:50] + '...'
        else:
            path_str = "Already solved"
        
        path_text = metrics_font.render(f"  {path_str}", True, COLOR_PANEL_TEXT)
        surface.blit(path_text, (content_x + 15, y_offset))
        
        if self.close_button:
            self.close_button.render(surface)
    
    def handle_click(self, mouse_pos):
        if not self.is_visible or not self.close_button:
            return False
        
        if self.close_button.is_clicked(mouse_pos):
            self.hide()
            return True
        return False
    
    def update_hover(self, mouse_pos):
        if self.is_visible and self.close_button:
            self.close_button.update_hover(mouse_pos)


class GameUI:
    def __init__(self, window_width, window_height):
        self.window_width = window_width
        self.window_height = window_height
        self.font_ui = pygame.font.SysFont(FONT_NAME, FONT_SIZE_UI)
        self.font_large = pygame.font.SysFont(FONT_NAME, 24)
    
    def draw_text(self, screen, text, x, y, font=None, color=COLOR_UI_TEXT):
        if font is None:
            font = self.font_ui
        text_surface = font.render(text, True, color)
        screen.blit(text_surface, (x, y))
    
    def draw_metrics(self, screen, moves, elapsed_time):
        moves_text = f"Moves: {moves}"
        self.draw_text(screen, moves_text, 20, 20)
        
        minutes = int(elapsed_time // 60)
        seconds = int(elapsed_time % 60)
        time_text = f"Time: {minutes:02d}:{seconds:02d}"
        self.draw_text(screen, time_text, 20, 45)
    
    def draw_solver_info(self, screen, solver_result, solver_type):
        if solver_result:
            y_offset = 480
            self.draw_text(screen, f"{solver_type} Solution:", 20, y_offset)
            self.draw_text(screen, f"Steps: {solver_result['steps']}", 20, y_offset + 25)
            self.draw_text(screen, f"Time: {solver_result['time_taken']:.3f}s", 20, y_offset + 50)
            self.draw_text(screen, f"Nodes: {solver_result['nodes_explored']}", 20, y_offset + 75)
    
    def draw_win_message(self, screen):
        win_text = "SOLVED!"
        text_surface = self.font_large.render(win_text, True, (0, 200, 0))
        text_rect = text_surface.get_rect(center=(self.window_width // 2, 30))
        
        padding = 10
        bg_rect = text_rect.inflate(padding * 2, padding * 2)
        pygame.draw.rect(screen, COLOR_BACKGROUND, bg_rect)
        pygame.draw.rect(screen, (0, 200, 0), bg_rect, 3)
        
        screen.blit(text_surface, text_rect)
    
    def draw_keyboard_legend(self, screen, controls):
        y_offset = self.window_height - 120
        small_font = pygame.font.SysFont(FONT_NAME, 12)
        
        for i, control in enumerate(controls):
            text_surface = small_font.render(control, True, COLOR_UI_TEXT)
            screen.blit(text_surface, (20, y_offset + i * 18))
