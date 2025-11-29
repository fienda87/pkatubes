#!/usr/bin/env python3
"""
Quick verification script for Phase 2 implementation.
Checks that all features are present and functional.
"""

import sys
import os

def check_file_exists(filepath, description):
    """Check if a file exists."""
    if os.path.exists(filepath):
        print(f"✓ {description}: {filepath}")
        return True
    else:
        print(f"✗ {description}: {filepath} NOT FOUND")
        return False

def check_import(module_path, items, description):
    """Check if module can be imported and contains expected items."""
    try:
        parts = module_path.split('.')
        module = __import__(module_path, fromlist=items)
        for item in items:
            if not hasattr(module, item):
                print(f"✗ {description}: {item} not found in {module_path}")
                return False
        print(f"✓ {description}: All items present in {module_path}")
        return True
    except Exception as e:
        print(f"✗ {description}: Failed to import {module_path}: {e}")
        return False

def main():
    print("=" * 60)
    print("Phase 2 Implementation Verification")
    print("=" * 60)
    
    all_checks_passed = True
    
    # Check file structure
    print("\n📁 Checking File Structure...")
    files_to_check = [
        ('sliding_puzzle/lib/__init__.py', 'lib/__init__.py'),
        ('sliding_puzzle/lib/cache.py', 'Cache module'),
        ('sliding_puzzle/utils/helpers.py', 'Helpers module'),
        ('sliding_puzzle/ui/components.py', 'Components module'),
        ('sliding_puzzle/ui/screens.py', 'Screens module'),
        ('sliding_puzzle/utils/constants.py', 'Constants module'),
        ('sliding_puzzle/main.py', 'Main module'),
    ]
    
    for filepath, description in files_to_check:
        if not check_file_exists(filepath, description):
            all_checks_passed = False
    
    # Change to sliding_puzzle directory for imports
    os.chdir('sliding_puzzle')
    sys.path.insert(0, os.getcwd())
    
    # Check imports
    print("\n📦 Checking Imports...")
    imports_to_check = [
        ('lib.cache', ['SolverCache'], 'Cache'),
        ('utils.helpers', ['is_solvable', 'generate_random_solvable_puzzle'], 'Helpers'),
        ('ui.components', ['Modal'], 'Modal component'),
        ('utils.constants', ['LEVELS'], 'Constants'),
    ]
    
    for module_path, items, description in imports_to_check:
        if not check_import(module_path, items, description):
            all_checks_passed = False
    
    # Check LEVELS configuration
    print("\n⚙️ Checking Configuration...")
    try:
        from utils.constants import LEVELS
        
        required_levels = ['easy', 'medium', 'hard', 'random_3x3']
        for level in required_levels:
            if level in LEVELS:
                print(f"✓ Level '{level}' present")
            else:
                print(f"✗ Level '{level}' missing")
                all_checks_passed = False
        
        if 'expert' in LEVELS:
            print("✗ Level 'expert' (4×4) should be removed")
            all_checks_passed = False
        else:
            print("✓ Level 'expert' (4×4) correctly removed")
        
        # Check all levels are 3×3
        for level_key, level_data in LEVELS.items():
            if level_data.get('grid_size') != 3:
                print(f"✗ Level '{level_key}' is not 3×3")
                all_checks_passed = False
        print("✓ All levels are 3×3")
        
    except Exception as e:
        print(f"✗ Configuration check failed: {e}")
        all_checks_passed = False
    
    # Test functionality
    print("\n🧪 Testing Core Functionality...")
    try:
        from utils.helpers import is_solvable, generate_random_solvable_puzzle
        from lib.cache import SolverCache
        
        # Test solvability
        goal = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
        solvable = [[1, 2, 3], [4, 5, 6], [7, 0, 8]]
        unsolvable = [[1, 2, 3], [4, 5, 6], [8, 7, 0]]
        
        if is_solvable(solvable, goal):
            print("✓ Solvability detection (solvable case)")
        else:
            print("✗ Solvability detection failed (solvable case)")
            all_checks_passed = False
        
        if not is_solvable(unsolvable, goal):
            print("✓ Solvability detection (unsolvable case)")
        else:
            print("✗ Solvability detection failed (unsolvable case)")
            all_checks_passed = False
        
        # Test random generation
        random_board = generate_random_solvable_puzzle(3)
        if is_solvable(random_board, goal):
            print("✓ Random puzzle generation (solvable)")
        else:
            print("✗ Random puzzle generation failed (not solvable)")
            all_checks_passed = False
        
        # Test cache
        cache = SolverCache(10)
        cache.set(solvable, 'BFS', {'steps': 1})
        cached = cache.get(solvable, 'BFS')
        if cached and cached['steps'] == 1:
            print("✓ Cache functionality")
        else:
            print("✗ Cache functionality failed")
            all_checks_passed = False
        
    except Exception as e:
        print(f"✗ Functionality test failed: {e}")
        import traceback
        traceback.print_exc()
        all_checks_passed = False
    
    # Summary
    print("\n" + "=" * 60)
    if all_checks_passed:
        print("✅ ALL CHECKS PASSED - Phase 2 implementation verified!")
        print("=" * 60)
        print("\nReady to run:")
        print("  cd sliding_puzzle")
        print("  python main.py")
        return 0
    else:
        print("❌ SOME CHECKS FAILED - Please review errors above")
        print("=" * 60)
        return 1

if __name__ == '__main__':
    sys.exit(main())
