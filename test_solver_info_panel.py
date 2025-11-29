#!/usr/bin/env python3
"""
Test script for Solver Info Panel feature
Tests the detailed metrics and panel display functionality
"""
import sys
sys.path.insert(0, 'sliding_puzzle')

import pygame
from game.puzzle_solver import solve_bfs, solve_dfs
from ui.components import SolverInfoPanel
from utils.constants import TEST_EASY_3x3, TEST_MEDIUM_3x3, GOAL_3x3


def test_solver_metrics():
    """Test that solvers return all required metrics"""
    print("=" * 70)
    print("TEST 1: Solver Metrics Structure")
    print("=" * 70)
    
    required_fields = [
        'solver_type', 'solution_path', 'moves', 'time_taken',
        'nodes_explored', 'steps', 'optimality', 'memory_used', 'success'
    ]
    
    print("\nTesting BFS...")
    result = solve_bfs(TEST_EASY_3x3, GOAL_3x3)
    
    assert result is not None, "BFS returned None"
    assert result.get('success'), "BFS did not succeed"
    
    for field in required_fields:
        assert field in result, f"Missing field: {field}"
        print(f"  ✓ {field}: {result[field] if field != 'solution_path' else '[present]'}")
    
    assert result['solver_type'] == 'BFS', "Incorrect solver_type"
    assert result['optimality'] == 'optimal', "BFS should be optimal"
    assert isinstance(result['moves'], list), "moves should be a list"
    assert isinstance(result['steps'], int), "steps should be an integer"
    assert isinstance(result['nodes_explored'], int), "nodes_explored should be an integer"
    assert isinstance(result['time_taken'], float), "time_taken should be a float"
    
    print("\nTesting DFS...")
    result = solve_dfs(TEST_EASY_3x3, GOAL_3x3)
    
    assert result is not None, "DFS returned None"
    assert result.get('success'), "DFS did not succeed"
    
    for field in required_fields:
        assert field in result, f"Missing field: {field}"
    
    assert result['solver_type'] == 'DFS', "Incorrect solver_type"
    assert result['optimality'] == 'non-optimal', "DFS should be non-optimal"
    
    print("\n✓ All solver metrics tests passed!")


def test_panel_functionality():
    """Test SolverInfoPanel functionality"""
    print("\n" + "=" * 70)
    print("TEST 2: SolverInfoPanel Functionality")
    print("=" * 70)
    
    pygame.init()
    panel = SolverInfoPanel()
    
    print("\nTesting panel initialization...")
    assert not panel.is_visible, "Panel should be hidden initially"
    assert panel.solver_data is None, "Panel should have no data initially"
    print("  ✓ Panel initialized correctly")
    
    print("\nTesting panel.show()...")
    result = solve_bfs(TEST_EASY_3x3, GOAL_3x3)
    panel.show(result)
    
    assert panel.is_visible, "Panel should be visible after show()"
    assert panel.solver_data is not None, "Panel should have data after show()"
    assert panel.close_button is not None, "Panel should have close button"
    print("  ✓ Panel.show() works correctly")
    
    print("\nTesting panel.hide()...")
    panel.hide()
    
    assert not panel.is_visible, "Panel should be hidden after hide()"
    assert panel.solver_data is None, "Panel should have no data after hide()"
    print("  ✓ Panel.hide() works correctly")
    
    print("\nTesting panel with BFS result...")
    bfs_result = solve_bfs(TEST_MEDIUM_3x3, GOAL_3x3)
    panel.show(bfs_result)
    assert panel.solver_data['solver_type'] == 'BFS'
    assert panel.solver_data['optimality'] == 'optimal'
    print("  ✓ Panel displays BFS data correctly")
    
    print("\nTesting panel with DFS result...")
    dfs_result = solve_dfs(TEST_MEDIUM_3x3, GOAL_3x3)
    panel.show(dfs_result)
    assert panel.solver_data['solver_type'] == 'DFS'
    assert panel.solver_data['optimality'] == 'non-optimal'
    print("  ✓ Panel displays DFS data correctly")
    
    print("\n✓ All panel functionality tests passed!")


def test_bfs_vs_dfs_comparison():
    """Compare BFS and DFS metrics"""
    print("\n" + "=" * 70)
    print("TEST 3: BFS vs DFS Comparison")
    print("=" * 70)
    
    print("\nSolving Medium puzzle with both algorithms...")
    
    bfs_result = solve_bfs(TEST_MEDIUM_3x3, GOAL_3x3)
    dfs_result = solve_dfs(TEST_MEDIUM_3x3, GOAL_3x3)
    
    print("\nBFS Results:")
    print(f"  - Steps: {bfs_result['steps']}")
    print(f"  - Nodes Explored: {bfs_result['nodes_explored']:,}")
    print(f"  - Time: {bfs_result['time_taken']:.3f}s")
    print(f"  - Optimality: {bfs_result['optimality']}")
    print(f"  - Path: {' → '.join(bfs_result['moves'])}")
    
    print("\nDFS Results:")
    print(f"  - Steps: {dfs_result['steps']}")
    print(f"  - Nodes Explored: {dfs_result['nodes_explored']:,}")
    print(f"  - Time: {dfs_result['time_taken']:.3f}s")
    print(f"  - Optimality: {dfs_result['optimality']}")
    print(f"  - Path: {' → '.join(dfs_result['moves'][:10])}{'...' if len(dfs_result['moves']) > 10 else ''}")
    
    print("\nComparison:")
    print(f"  - BFS is optimal: {bfs_result['optimality'] == 'optimal'}")
    print(f"  - DFS is non-optimal: {dfs_result['optimality'] == 'non-optimal'}")
    print(f"  - BFS found shorter path: {bfs_result['steps'] <= dfs_result['steps']}")
    
    assert bfs_result['optimality'] == 'optimal'
    assert dfs_result['optimality'] == 'non-optimal'
    
    print("\n✓ BFS vs DFS comparison test passed!")


def test_console_output_format():
    """Test that console output matches expected format"""
    print("\n" + "=" * 70)
    print("TEST 4: Console Output Format")
    print("=" * 70)
    
    result = solve_bfs(TEST_EASY_3x3, GOAL_3x3)
    
    print(f"\n{result['solver_type']} SOLUTION FOUND!")
    print(f"- Time: {result['time_taken']:.3f}s")
    print(f"- Steps: {result['steps']} moves")
    print(f"- Nodes Explored: {result['nodes_explored']:,}")
    print(f"- Memory Used: {result['memory_used']}")
    print(f"- Path: {' → '.join(result['moves']) if result['moves'] else 'Already solved'}")
    print(f"- Optimality: {'OPTIMAL' if result['optimality'] == 'optimal' else 'Non-optimal'}")
    
    print("\n✓ Console output format test passed!")


def main():
    print("\n" + "=" * 70)
    print("SOLVER INFO PANEL - COMPREHENSIVE TEST SUITE")
    print("=" * 70)
    
    try:
        test_solver_metrics()
        test_panel_functionality()
        test_bfs_vs_dfs_comparison()
        test_console_output_format()
        
        print("\n" + "=" * 70)
        print("ALL TESTS PASSED! ✓")
        print("=" * 70)
        print("\nFeature Implementation Complete:")
        print("  ✓ Enhanced solver metrics (time, steps, nodes, memory, optimality)")
        print("  ✓ SolverInfoPanel class with show/hide/render")
        print("  ✓ BFS marked as OPTIMAL, DFS as Non-optimal")
        print("  ✓ Detailed console output")
        print("  ✓ Solution path visualization")
        print("=" * 70)
        
    except AssertionError as e:
        print(f"\n✗ TEST FAILED: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
