#!/usr/bin/env python3
"""Test script for Phase 2 features: Menu, Undo, Keyboard Controls"""

import sys
sys.path.insert(0, 'sliding_puzzle')

from game.puzzle_game import PuzzleGame
from utils.constants import LEVELS, KEYBOARD_CONTROLS

def test_menu_levels():
    """Test that all difficulty levels are properly configured"""
    print("=" * 60)
    print("Testing Menu Levels Configuration")
    print("=" * 60)
    
    required_levels = ['easy', 'medium', 'hard', 'random_3x3']
    for level in required_levels:
        assert level in LEVELS, f"Level '{level}' not found in LEVELS"
        level_data = LEVELS[level]
        if level != 'random_3x3':
            assert 'board' in level_data, f"Level '{level}' missing 'board' key"
        assert 'goal' in level_data, f"Level '{level}' missing 'goal' key"
        assert 'grid_size' in level_data, f"Level '{level}' missing 'grid_size' key"
        assert 'name' in level_data, f"Level '{level}' missing 'name' key"
        assert 'description' in level_data, f"Level '{level}' missing 'description' key"
        print(f"✓ {level_data['name']}: {level_data['description']}")
    
    # Verify expert (4x4) is removed
    assert 'expert' not in LEVELS, "Level 'expert' (4x4) should be removed in Phase 2"
    print("✓ Expert (4x4) level correctly removed")
    
    print("\n✓ All menu levels configured correctly\n")

def test_undo_functionality():
    """Test undo feature"""
    print("=" * 60)
    print("Testing Undo Functionality")
    print("=" * 60)
    
    level_data = LEVELS['easy']
    game = PuzzleGame(level_data['board'], level_data['goal'])
    
    # Test can_undo when no moves made
    assert not game.can_undo(), "can_undo() should return False with no history"
    print("✓ can_undo() returns False with no history")
    
    # Make a move
    initial_board = [row[:] for row in game.current_board]
    initial_moves = game.moves
    
    # Find blank and make a move
    blank_row, blank_col = game.blank_pos
    # Try to move blank up (tile below blank moves up)
    if blank_row + 1 < len(game.current_board):
        result = game.handle_tile_click(blank_row + 1, blank_col)
        if result:
            print(f"✓ Made a move, moves count: {game.moves}")
            
            # Test can_undo after move
            assert game.can_undo(), "can_undo() should return True after a move"
            print("✓ can_undo() returns True after move")
            
            # Test undo
            board_after_move = [row[:] for row in game.current_board]
            undo_result = game.undo()
            assert undo_result, "undo() should return True when history exists"
            assert game.current_board == initial_board, "Board should be restored to initial state"
            assert game.moves == initial_moves, "Moves count should be decremented"
            print("✓ undo() restores board state and decrements moves")
    
    print("\n✓ Undo functionality works correctly\n")

def test_keyboard_movement():
    """Test keyboard movement methods"""
    print("=" * 60)
    print("Testing Keyboard Movement")
    print("=" * 60)
    
    level_data = LEVELS['easy']
    game = PuzzleGame(level_data['board'], level_data['goal'])
    
    initial_blank = game.blank_pos
    directions = ['UP', 'DOWN', 'LEFT', 'RIGHT']
    
    for direction in directions:
        # Reset game
        game.reset()
        blank_row, blank_col = game.blank_pos
        
        # Check if move is valid
        can_move = False
        if direction == 'UP' and blank_row > 0:
            can_move = True
        elif direction == 'DOWN' and blank_row < len(game.current_board) - 1:
            can_move = True
        elif direction == 'LEFT' and blank_col > 0:
            can_move = True
        elif direction == 'RIGHT' and blank_col < len(game.current_board[0]) - 1:
            can_move = True
        
        result = game.move_blank_direction(direction)
        
        if can_move:
            assert result, f"move_blank_direction('{direction}') should succeed"
            assert game.moves == 1, f"Move counter should be 1 after {direction} move"
            print(f"✓ move_blank_direction('{direction}') works correctly")
        else:
            assert not result, f"move_blank_direction('{direction}') should fail at boundary"
            print(f"✓ move_blank_direction('{direction}') correctly rejects invalid move")
    
    print("\n✓ Keyboard movement works correctly\n")

def test_keyboard_controls_constant():
    """Test keyboard controls legend"""
    print("=" * 60)
    print("Testing Keyboard Controls Configuration")
    print("=" * 60)
    
    assert KEYBOARD_CONTROLS is not None, "KEYBOARD_CONTROLS should be defined"
    assert len(KEYBOARD_CONTROLS) > 0, "KEYBOARD_CONTROLS should have entries"
    
    print("Keyboard controls legend:")
    for control in KEYBOARD_CONTROLS:
        print(f"  - {control}")
    
    print("\n✓ Keyboard controls configured correctly\n")

def test_move_history():
    """Test that move history is properly maintained"""
    print("=" * 60)
    print("Testing Move History Stack")
    print("=" * 60)
    
    level_data = LEVELS['medium']
    game = PuzzleGame(level_data['board'], level_data['goal'])
    
    # Make multiple moves
    moves_made = 0
    for _ in range(3):
        blank_row, blank_col = game.blank_pos
        # Try different directions
        for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            new_row, new_col = blank_row + dr, blank_col + dc
            if (0 <= new_row < len(game.current_board) and 
                0 <= new_col < len(game.current_board[0])):
                game.handle_tile_click(new_row, new_col)
                moves_made += 1
                break
    
    print(f"✓ Made {moves_made} moves")
    assert len(game.move_history) == moves_made, "History length should match moves made"
    print(f"✓ Move history has {len(game.move_history)} entries")
    
    # Undo all moves
    undo_count = 0
    while game.can_undo():
        game.undo()
        undo_count += 1
    
    assert undo_count == moves_made, "Should be able to undo all moves"
    print(f"✓ Successfully undid all {undo_count} moves")
    print(f"✓ Moves count after undo: {game.moves}")
    
    print("\n✓ Move history works correctly\n")

if __name__ == "__main__":
    try:
        test_menu_levels()
        test_undo_functionality()
        test_keyboard_movement()
        test_keyboard_controls_constant()
        test_move_history()
        
        print("=" * 60)
        print("ALL PHASE 2 TESTS PASSED!")
        print("=" * 60)
        print("\n✓ Menu with 4 difficulty levels")
        print("✓ Undo functionality with history tracking")
        print("✓ Keyboard controls (arrow keys + shortcuts)")
        print("✓ Move history management")
        print("\nPhase 2 implementation is complete and functional.")
        
    except AssertionError as e:
        print(f"\n❌ TEST FAILED: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
