#!/usr/bin/env python3
import sys
sys.path.insert(0, 'sliding_puzzle')

from game.puzzle_solver import solve_bfs, solve_dfs
from utils.constants import *


def test_solver(name, initial_board, goal_board, solver_func):
    print(f"\n{'='*60}")
    print(f"Testing {name}")
    print(f"{'='*60}")
    print(f"Initial Board:")
    for row in initial_board:
        print(row)
    
    result = solver_func(initial_board, goal_board)
    
    if result:
        print(f"\n✓ Solution Found!")
        print(f"  Steps: {result['steps']}")
        print(f"  Time: {result['time_taken']:.4f}s")
        print(f"  Nodes Explored: {result['nodes_explored']}")
        
        if result['solution_path']:
            print(f"\n  Final Board:")
            final_board = result['solution_path'][-1].board
            for row in final_board:
                print(f"  {row}")
    else:
        print(f"\n✗ No solution found!")
    
    return result


def main():
    print("=" * 60)
    print("SLIDING PUZZLE SOLVER TEST SUITE")
    print("=" * 60)
    
    test_cases = [
        ("Easy 3x3 (BFS)", TEST_EASY_3x3, GOAL_3x3, solve_bfs),
        ("Easy 3x3 (DFS)", TEST_EASY_3x3, GOAL_3x3, solve_dfs),
        ("Medium 3x3 (BFS)", TEST_MEDIUM_3x3, GOAL_3x3, solve_bfs),
        ("Medium 3x3 (DFS)", TEST_MEDIUM_3x3, GOAL_3x3, solve_dfs),
        ("Expert 4x4 (BFS)", TEST_EXPERT_4x4, GOAL_4x4, solve_bfs),
        ("Expert 4x4 (DFS)", TEST_EXPERT_4x4, GOAL_4x4, solve_dfs),
    ]
    
    results = []
    for name, initial, goal, solver in test_cases:
        result = test_solver(name, initial, goal, solver)
        results.append((name, result))
    
    print(f"\n{'='*60}")
    print("SUMMARY")
    print(f"{'='*60}")
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        steps = result['steps'] if result else "N/A"
        print(f"{name:30s} {status:10s} Steps: {steps}")
    
    print(f"\n{'='*60}")
    print("All tests completed!")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()
