#!/usr/bin/env python3
"""
Comprehensive validation script for Sliding Puzzle implementation
"""
import sys
import os

sys.path.insert(0, 'sliding_puzzle')

from game.puzzle_state import PuzzleState
from game.puzzle_solver import solve_bfs, solve_dfs
from game.puzzle_game import PuzzleGame
from utils.constants import *


def test_puzzle_state():
    """Test PuzzleState class implementation"""
    print("\n" + "="*60)
    print("TESTING: PuzzleState Class")
    print("="*60)
    
    board = [[1, 2, 3], [4, 5, 6], [7, 0, 8]]
    state = PuzzleState(board)
    
    tests_passed = 0
    total_tests = 5
    
    # Test 1: find_blank
    if state.blank_pos == (2, 1):
        print("✓ find_blank() returns correct position")
        tests_passed += 1
    else:
        print(f"✗ find_blank() failed: expected (2, 1), got {state.blank_pos}")
    
    # Test 2: get_possible_moves
    moves = state.get_possible_moves()
    if len(moves) == 3:  # Can move up, left, right (not down)
        print("✓ get_possible_moves() generates correct number of moves")
        tests_passed += 1
    else:
        print(f"✗ get_possible_moves() failed: expected 3 moves, got {len(moves)}")
    
    # Test 3: is_goal
    if not state.is_goal(GOAL_3x3):
        print("✓ is_goal() correctly identifies non-goal state")
        tests_passed += 1
    else:
        print("✗ is_goal() failed: incorrectly identified as goal")
    
    # Test 4: get_board_tuple
    board_tuple = state.get_board_tuple()
    if isinstance(board_tuple, tuple) and len(board_tuple) == 3:
        print("✓ get_board_tuple() returns hashable tuple")
        tests_passed += 1
    else:
        print("✗ get_board_tuple() failed")
    
    # Test 5: __eq__ and __hash__
    state2 = PuzzleState(board)
    if state == state2 and hash(state) == hash(state2):
        print("✓ __eq__ and __hash__ work correctly")
        tests_passed += 1
    else:
        print("✗ __eq__ and __hash__ failed")
    
    print(f"\nPuzzleState Tests: {tests_passed}/{total_tests} passed")
    return tests_passed == total_tests


def test_bfs_solver():
    """Test BFS solver implementation"""
    print("\n" + "="*60)
    print("TESTING: BFS Solver")
    print("="*60)
    
    tests_passed = 0
    total_tests = 3
    
    # Test 1: Easy puzzle
    result = solve_bfs(TEST_EASY_3x3, GOAL_3x3)
    if result and result['steps'] == 1:
        print(f"✓ Easy 3x3: Found optimal solution in {result['steps']} step(s)")
        tests_passed += 1
    else:
        print("✗ Easy 3x3 failed")
    
    # Test 2: Medium puzzle
    result = solve_bfs(TEST_MEDIUM_3x3, GOAL_3x3)
    if result and result['steps'] <= 10:  # Should be around 5
        print(f"✓ Medium 3x3: Found solution in {result['steps']} step(s)")
        print(f"  Time: {result['time_taken']:.4f}s")
        print(f"  Nodes explored: {result['nodes_explored']}")
        tests_passed += 1
    else:
        print("✗ Medium 3x3 failed")
    
    # Test 3: Already solved
    result = solve_bfs(GOAL_3x3, GOAL_3x3)
    if result and result['steps'] == 0:
        print("✓ Already solved: Correctly returns 0 steps")
        tests_passed += 1
    else:
        print("✗ Already solved test failed")
    
    print(f"\nBFS Tests: {tests_passed}/{total_tests} passed")
    return tests_passed == total_tests


def test_dfs_solver():
    """Test DFS solver implementation"""
    print("\n" + "="*60)
    print("TESTING: DFS Solver")
    print("="*60)
    
    tests_passed = 0
    total_tests = 2
    
    # Test 1: Easy puzzle
    result = solve_dfs(TEST_EASY_3x3, GOAL_3x3)
    if result and result['steps'] >= 1:
        print(f"✓ Easy 3x3: Found solution in {result['steps']} step(s)")
        tests_passed += 1
    else:
        print("✗ Easy 3x3 failed")
    
    # Test 2: Depth limit respected
    result = solve_dfs(TEST_MEDIUM_3x3, GOAL_3x3, depth_limit=50)
    if result:
        print(f"✓ Medium 3x3: Found solution in {result['steps']} step(s)")
        print(f"  Time: {result['time_taken']:.4f}s")
        print(f"  Nodes explored: {result['nodes_explored']}")
        tests_passed += 1
    else:
        print("✗ Medium 3x3 failed or exceeded depth limit")
    
    print(f"\nDFS Tests: {tests_passed}/{total_tests} passed")
    return tests_passed == total_tests


def test_puzzle_game():
    """Test PuzzleGame manager"""
    print("\n" + "="*60)
    print("TESTING: PuzzleGame Manager")
    print("="*60)
    
    tests_passed = 0
    total_tests = 5
    
    game = PuzzleGame(TEST_EASY_3x3, GOAL_3x3)
    
    # Test 1: Initial state
    if game.moves == 0 and game.blank_pos == (2, 1):
        print("✓ Initial state correct")
        tests_passed += 1
    else:
        print("✗ Initial state failed")
    
    # Test 2: Valid tile click
    if game.handle_tile_click(2, 2):  # Adjacent to blank
        print("✓ Valid tile click accepted")
        tests_passed += 1
    else:
        print("✗ Valid tile click failed")
    
    # Test 3: Move counter
    if game.moves == 1:
        print("✓ Move counter incremented")
        tests_passed += 1
    else:
        print(f"✗ Move counter failed: expected 1, got {game.moves}")
    
    # Test 4: Is solved
    if game.is_solved():
        print("✓ is_solved() correctly detects win")
        tests_passed += 1
    else:
        print("✗ is_solved() failed")
    
    # Test 5: Reset
    game.reset()
    if game.moves == 0 and not game.is_solved():
        print("✓ reset() works correctly")
        tests_passed += 1
    else:
        print("✗ reset() failed")
    
    print(f"\nPuzzleGame Tests: {tests_passed}/{total_tests} passed")
    return tests_passed == total_tests


def test_folder_structure():
    """Test folder structure"""
    print("\n" + "="*60)
    print("TESTING: Folder Structure")
    print("="*60)
    
    required_files = [
        'sliding_puzzle/main.py',
        'sliding_puzzle/game/__init__.py',
        'sliding_puzzle/game/puzzle_state.py',
        'sliding_puzzle/game/puzzle_solver.py',
        'sliding_puzzle/game/puzzle_game.py',
        'sliding_puzzle/ui/__init__.py',
        'sliding_puzzle/ui/components.py',
        'sliding_puzzle/ui/screens.py',
        'sliding_puzzle/utils/__init__.py',
        'sliding_puzzle/utils/constants.py',
    ]
    
    required_dirs = [
        'sliding_puzzle/assets/fonts',
        'sliding_puzzle/assets/images',
    ]
    
    tests_passed = 0
    total_tests = len(required_files) + len(required_dirs)
    
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✓ {file_path}")
            tests_passed += 1
        else:
            print(f"✗ {file_path} missing")
    
    for dir_path in required_dirs:
        if os.path.isdir(dir_path):
            print(f"✓ {dir_path}/")
            tests_passed += 1
        else:
            print(f"✗ {dir_path}/ missing")
    
    print(f"\nFolder Structure Tests: {tests_passed}/{total_tests} passed")
    return tests_passed == total_tests


def main():
    print("="*60)
    print("SLIDING PUZZLE IMPLEMENTATION VALIDATION")
    print("="*60)
    
    results = {
        "PuzzleState": test_puzzle_state(),
        "BFS Solver": test_bfs_solver(),
        "DFS Solver": test_dfs_solver(),
        "PuzzleGame": test_puzzle_game(),
        "Folder Structure": test_folder_structure(),
    }
    
    print("\n" + "="*60)
    print("FINAL RESULTS")
    print("="*60)
    
    all_passed = True
    for category, passed in results.items():
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{category:20s}: {status}")
        if not passed:
            all_passed = False
    
    print("="*60)
    
    if all_passed:
        print("\n✅ ALL TESTS PASSED! Implementation is complete.")
        return 0
    else:
        print("\n❌ Some tests failed. Please review the output above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
