#!/usr/bin/env python3
"""
Vintage DOS Emulator
A 1980s-style personal computer simulator with boot sequence, DOS prompt, and Minesweeper.
"""

import pygame
import sys
import os
import time

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.boot_sequence import BootSequence
from src.dos_prompt import DOSPrompt
from src.minesweeper import Minesweeper
from src.f16_game import F16Game

class VintageDOSEmulator:
    def __init__(self):
        # Initialize Pygame
        pygame.init()
        pygame.mixer.init()
        
        # Screen settings - authentic 1980s resolution
        self.SCREEN_WIDTH = 640
        self.SCREEN_HEIGHT = 480
        self.screen = pygame.display.set_mode((self.SCREEN_WIDTH, self.SCREEN_HEIGHT))
        pygame.display.set_caption("JackOS Personal Computer")
        
        # Disable anti-aliasing for authentic pixelated look
        pygame.font.init()
        
        # Load retro font (fallback to system monospace if custom not available)
        try:
            # Try to load a more authentic DOS-style font
            self.font = pygame.font.Font(None, 16)  # Small pixelated font
        except:
            self.font = pygame.font.SysFont('courier', 14)  # Fallback monospace
        
        # Disable smooth scaling for pixel-perfect rendering
        pygame.display.set_mode((self.SCREEN_WIDTH, self.SCREEN_HEIGHT), pygame.SCALED)
        
        # Application state
        self.STATE_BOOT = 0
        self.STATE_DOS = 1
        self.STATE_MINESWEEPER = 2
        self.STATE_F16 = 3
        
        self.current_state = self.STATE_BOOT
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Initialize components
        self.boot_sequence = BootSequence(self.screen, self.font)
        self.dos_prompt = DOSPrompt(self.screen, self.font)
        self.minesweeper = None  # Created when needed
        self.f16_game = None  # Created when needed
        
        # Sound effects (optional)
        self.setup_sounds()
        
        # Play boot beep
        self.play_boot_sound()

    def setup_sounds(self):
        """Setup sound effects"""
        try:
            # Create simple beep sounds programmatically
            sample_rate = 22050
            duration = 0.1
            
            # Boot beep
            self.boot_beep = self.generate_beep(800, duration, sample_rate)
            
            # Key click sound
            self.key_click = self.generate_beep(1200, 0.05, sample_rate)
            
        except Exception as e:
            print(f"Sound initialization failed: {e}")
            self.boot_beep = None
            self.key_click = None

    def generate_beep(self, frequency, duration, sample_rate):
        """Generate a simple beep sound"""
        import numpy as np
        frames = int(duration * sample_rate)
        arr = np.zeros((frames, 2))
        
        for i in range(frames):
            wave = np.sin(frequency * 2 * np.pi * i / sample_rate)
            arr[i][0] = wave * 0.3  # Left channel
            arr[i][1] = wave * 0.3  # Right channel
        
        return pygame.sndarray.make_sound((arr * 32767).astype(np.int16))

    def play_boot_sound(self):
        """Play boot sound if available"""
        try:
            if self.boot_beep:
                self.boot_beep.play()
        except:
            pass  # Silently fail if sound doesn't work

    def play_key_sound(self):
        """Play key click sound if available"""
        try:
            if self.key_click:
                self.key_click.play()
        except:
            pass

    def handle_events(self):
        """Handle pygame events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                
            elif event.type == pygame.KEYDOWN:
                if self.current_state == self.STATE_DOS:
                    self.dos_prompt.handle_keypress(event)
                    self.play_key_sound()
                    
                elif self.current_state == self.STATE_MINESWEEPER:
                    if self.minesweeper:
                        self.minesweeper.handle_keypress(event)
                        
                elif self.current_state == self.STATE_F16:
                    if self.f16_game:
                        self.f16_game.handle_keypress(event)
                        
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if self.current_state == self.STATE_MINESWEEPER:
                    if self.minesweeper:
                        right_click = event.button == 3
                        self.minesweeper.handle_click(event.pos, right_click)
                        
                # F16 game uses keyboard only, no mouse handling needed

    def update(self):
        """Update application state"""
        current_time = time.time()
        
        if self.current_state == self.STATE_BOOT:
            boot_complete = self.boot_sequence.update(current_time)
            if boot_complete:
                self.current_state = self.STATE_DOS
                
        elif self.current_state == self.STATE_DOS:
            self.dos_prompt.update(current_time)
            
            # Check if minesweeper should be launched
            if self.dos_prompt.should_launch_mines():
                self.minesweeper = Minesweeper(self.screen, self.font)
                self.current_state = self.STATE_MINESWEEPER
                
            # Check if F16 game should be launched
            if self.dos_prompt.should_launch_f16():
                self.f16_game = F16Game(self.screen, self.font)
                self.current_state = self.STATE_F16
                
        elif self.current_state == self.STATE_MINESWEEPER:
            if self.minesweeper:
                self.minesweeper.update(current_time)
                
                # Check if we should return to DOS
                if self.minesweeper.should_return_to_dos_prompt():
                    self.current_state = self.STATE_DOS
                    
        elif self.current_state == self.STATE_F16:
            if self.f16_game:
                # Handle continuous key presses for F16
                keys = pygame.key.get_pressed()
                self.f16_game.handle_keys(keys)
                
                self.f16_game.update(current_time)
                
                # Check if we should return to DOS
                if self.f16_game.should_return_to_dos_prompt():
                    self.current_state = self.STATE_DOS

    def draw(self):
        """Draw current state"""
        if self.current_state == self.STATE_BOOT:
            self.boot_sequence.draw()
            
        elif self.current_state == self.STATE_DOS:
            self.dos_prompt.draw()
            
        elif self.current_state == self.STATE_MINESWEEPER:
            if self.minesweeper:
                self.minesweeper.draw()
                
        elif self.current_state == self.STATE_F16:
            if self.f16_game:
                self.f16_game.draw()
        
        pygame.display.flip()

    def run(self):
        """Main application loop"""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            
            # Maintain 60 FPS (though the retro feel might benefit from lower)
            self.clock.tick(60)
        
        pygame.quit()
        sys.exit()

    def cleanup(self):
        """Cleanup resources"""
        pygame.quit()

def main():
    """Entry point"""
    try:
        # Check if numpy is available for sound generation
        try:
            import numpy
        except ImportError:
            print("Note: numpy not available, sound effects disabled")
        
        emulator = VintageDOSEmulator()
        emulator.run()
        
    except KeyboardInterrupt:
        print("\nExiting...")
        pygame.quit()
        sys.exit()
    except Exception as e:
        print(f"Error: {e}")
        pygame.quit()
        sys.exit(1)

if __name__ == "__main__":
    main()