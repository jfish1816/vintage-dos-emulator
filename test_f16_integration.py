#!/usr/bin/env python3
"""
Test script to verify F16 game integration without requiring display
"""

import sys
import os

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

def test_imports():
    """Test that all modules can be imported"""
    try:
        from src.boot_sequence import BootSequence
        print("✓ BootSequence imported successfully")
    except Exception as e:
        print(f"✗ BootSequence import failed: {e}")
        return False
        
    try:
        from src.file_system import FileSystem
        print("✓ FileSystem imported successfully")
    except Exception as e:
        print(f"✗ FileSystem import failed: {e}")
        return False
        
    try:
        from src.dos_prompt import DOSPrompt
        print("✓ DOSPrompt imported successfully")
    except Exception as e:
        print(f"✗ DOSPrompt import failed: {e}")
        return False
        
    try:
        from src.minesweeper import Minesweeper
        print("✓ Minesweeper imported successfully")
    except Exception as e:
        print(f"✗ Minesweeper import failed: {e}")
        return False
        
    try:
        from src.f16_game import F16Game
        print("✓ F16Game imported successfully")
    except Exception as e:
        print(f"✗ F16Game import failed: {e}")
        return False
        
    return True

def test_file_system():
    """Test that F16.EXE is in the file system"""
    try:
        from src.file_system import FileSystem
        fs = FileSystem()
        
        if fs.file_exists("F16.EXE"):
            print("✓ F16.EXE found in file system")
        else:
            print("✗ F16.EXE not found in file system")
            return False
            
        # Test directory listing includes F16.EXE
        dir_lines = fs.get_dir_listing()
        f16_found = any("F16" in line for line in dir_lines)
        if f16_found:
            print("✓ F16.EXE appears in DIR listing")
        else:
            print("✗ F16.EXE missing from DIR listing")
            return False
            
        return True
    except Exception as e:
        print(f"✗ FileSystem test failed: {e}")
        return False

def test_dos_prompt_methods():
    """Test DOS prompt F16 launch methods"""
    try:
        import pygame
        pygame.init()
        # Create a minimal surface for testing
        screen = pygame.Surface((640, 480))
        font = pygame.font.Font(None, 16)
        
        from src.dos_prompt import DOSPrompt
        dos = DOSPrompt(screen, font)
        
        # Test that the method exists and works
        if hasattr(dos, 'should_launch_f16'):
            print("✓ should_launch_f16 method exists")
        else:
            print("✗ should_launch_f16 method missing")
            return False
            
        # Test initial state
        if not dos.should_launch_f16():
            print("✓ should_launch_f16 initially returns False")
        else:
            print("✗ should_launch_f16 should initially return False")
            return False
            
        # Simulate RUN F16.EXE command
        dos.process_command("RUN F16.EXE")
        
        # Test that flag is set
        if dos.should_launch_f16():
            print("✓ should_launch_f16 returns True after RUN F16.EXE")
        else:
            print("✗ should_launch_f16 should return True after RUN F16.EXE")
            return False
            
        # Test that flag is reset
        if not dos.should_launch_f16():
            print("✓ should_launch_f16 flag resets after check")
        else:
            print("✗ should_launch_f16 flag should reset after check")
            return False
            
        pygame.quit()
        return True
        
    except Exception as e:
        print(f"✗ DOS prompt method test failed: {e}")
        pygame.quit()
        return False

def main():
    """Run all tests"""
    print("Testing F16 Game Integration...")
    print("=" * 40)
    
    success = True
    
    print("\n1. Testing module imports:")
    success &= test_imports()
    
    print("\n2. Testing file system:")
    success &= test_file_system()
    
    print("\n3. Testing DOS prompt methods:")
    success &= test_dos_prompt_methods()
    
    print("\n" + "=" * 40)
    if success:
        print("🎉 All tests passed! F16 integration is working correctly.")
        print("The application should run properly in a display environment.")
    else:
        print("❌ Some tests failed. Please check the errors above.")
        
    return success

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)