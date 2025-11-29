#!/usr/bin/env python3
"""Integration test for Phase 2 features"""

import sys
sys.path.insert(0, 'sliding_puzzle')

import pygame
from ui.screens import MenuScreen, GameScreen
from game.puzzle_game import PuzzleGame
from utils.constants import *

def test_menu_screen_creation():
    """Test that menu screen can be created without errors"""
    print("Testing MenuScreen creation...")
    pygame.init()
    menu = MenuScreen(WINDOW_WIDTH, WINDOW_HEIGHT)
    assert menu is not None
    assert len(menu.buttons) == 4
    print("✓ MenuScreen created successfully with 4 difficulty buttons")
    pygame.quit()

def test_game_screen_with_new_buttons():
    """Test that game screen has new buttons"""
    print("\nTesting GameScreen with new buttons...")
    pygame.init()
    game_screen = GameScreen(WINDOW_WIDTH, WINDOW_HEIGHT, 3)
    assert game_screen.button_undo is not None
    assert game_screen.button_back is not None
    assert len(game_screen.buttons) == 5  # BFS, DFS, Reset, Undo, Back
    print("✓ GameScreen has all 5 buttons (including Undo and Back)")
    pygame.quit()

def test_game_initialization_from_levels():
    """Test that games can be initialized from LEVELS data"""
    print("\nTesting game initialization from LEVELS...")
    for difficulty in ['easy', 'medium', 'hard', 'expert']:
        level_data = LEVELS[difficulty]
        game = PuzzleGame(level_data['board'], level_data['goal'])
        assert game is not None
        assert game.current_board is not None
        assert len(game.current_board) == level_data['grid_size']
        print(f"✓ {level_data['name']} game initialized correctly ({level_data['grid_size']}x{level_data['grid_size']})")

def test_undo_with_keyboard_moves():
    """Test that undo works with keyboard moves"""
    print("\nTesting undo with keyboard moves...")
    level_data = LEVELS['easy']
    game = PuzzleGame(level_data['board'], level_data['goal'])
    
    # Make keyboard moves
    moves_made = []
    for direction in ['UP', 'DOWN', 'LEFT', 'RIGHT']:
        initial_pos = game.blank_pos
        result = game.move_blank_direction(direction)
        if result:
            moves_made.append(direction)
            assert game.blank_pos != initial_pos, f"{direction} move should change position"
    
    print(f"✓ Made {len(moves_made)} keyboard moves")
    
    # Undo all moves
    for i in range(len(moves_made)):
        assert game.can_undo(), f"Should be able to undo move {i+1}"
        game.undo()
    
    assert not game.can_undo(), "Should have no more moves to undo"
    print(f"✓ Successfully undid all {len(moves_made)} keyboard moves")

def test_button_disabled_state():
    """Test that button disabled state works"""
    print("\nTesting button disabled state...")
    pygame.init()
    from ui.components import UIButton
    
    button = UIButton(10, 10, 100, 40, "Test")
    assert not button.is_disabled
    
    button.is_disabled = True
    assert not button.is_clicked((50, 25))  # Click should not register when disabled
    print("✓ Disabled buttons don't register clicks")
    
    button.is_disabled = False
    assert button.is_clicked((50, 25))  # Click should register when enabled
    print("✓ Enabled buttons register clicks")
    pygame.quit()

def test_complete_workflow():
    """Test a complete game workflow"""
    print("\nTesting complete workflow...")
    
    # Select medium difficulty
    level_data = LEVELS['medium']
    game = PuzzleGame(level_data['board'], level_data['goal'])
    initial_moves = game.moves
    
    # Make some moves (try all directions until we get 2 successful moves)
    moves_made = 0
    for direction in ['UP', 'DOWN', 'LEFT', 'RIGHT', 'UP', 'DOWN', 'LEFT', 'RIGHT']:
        if game.move_blank_direction(direction):
            moves_made += 1
            if moves_made == 2:
                break
    
    assert game.moves == 2, "Should have made 2 moves"
    print("✓ Made 2 moves using keyboard")
    
    # Undo one move
    game.undo()
    assert game.moves == 1, "Moves should have decreased to 1"
    print("✓ Undo decreased move count")
    
    # Reset
    game.reset()
    assert game.moves == 0, "Reset should set moves to 0"
    assert not game.can_undo(), "Reset should clear history"
    print("✓ Reset cleared moves and history")

def test_all_levels_load():
    """Test that all level configurations are valid"""
    print("\nTesting all level configurations...")
    for difficulty, level_data in LEVELS.items():
        board = level_data['board']
        goal = level_data['goal']
        grid_size = level_data['grid_size']
        
        assert len(board) == grid_size, f"{difficulty}: board rows != grid_size"
        assert len(goal) == grid_size, f"{difficulty}: goal rows != grid_size"
        
        for row in board:
            assert len(row) == grid_size, f"{difficulty}: board column != grid_size"
        
        for row in goal:
            assert len(row) == grid_size, f"{difficulty}: goal column != grid_size"
        
        print(f"✓ {difficulty.capitalize()}: {grid_size}x{grid_size} board is valid")

if __name__ == "__main__":
    try:
        print("=" * 60)
        print("PHASE 2 INTEGRATION TESTS")
        print("=" * 60)
        
        test_menu_screen_creation()
        test_game_screen_with_new_buttons()
        test_game_initialization_from_levels()
        test_undo_with_keyboard_moves()
        test_button_disabled_state()
        test_complete_workflow()
        test_all_levels_load()
        
        print("\n" + "=" * 60)
        print("ALL INTEGRATION TESTS PASSED!")
        print("=" * 60)
        print("\nPhase 2 features are fully integrated and working:")
        print("  ✓ Menu screen with 4 difficulty levels")
        print("  ✓ Game screen with undo and back buttons")
        print("  ✓ Undo functionality with move history")
        print("  ✓ Keyboard controls for movement and shortcuts")
        print("  ✓ Button disabled states")
        print("  ✓ Complete game workflow")
        print("\nReady for production use!")
        
    except AssertionError as e:
        print(f"\n❌ TEST FAILED: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
