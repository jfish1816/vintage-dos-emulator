import pygame
import time
import random

class BootSequence:
    def __init__(self, screen, font):
        self.screen = screen
        self.font = font
        self.boot_messages = [
            "TechCore BIOS v1.04",
            "Copyright (C) 1987-1989 TechCore Systems",
            "",
            "Memory Test:",
            "  Base Memory: 640KB OK",
            "  Extended Memory: 7168KB OK",
            "",
            "Disk Drives:",
            "  A: Floppy Disk Drive",
            "  C: Hard Disk Drive (20MB)",
            "",
            "Loading system files...",
            "CONFIG.SYS loaded",
            "AUTOEXEC.BAT loaded",
            "",
            "Starting DOS...",
        ]
        self.current_line = 0
        self.char_index = 0
        self.last_char_time = 0
        self.line_delay = 0.05  # Delay between characters
        self.flicker_chance = 0.02  # Chance of flickering
        self.boot_complete = False

    def update(self, current_time):
        if self.boot_complete:
            return True
            
        # Add typing effect with occasional flickering
        if current_time - self.last_char_time > self.line_delay:
            if self.current_line < len(self.boot_messages):
                current_msg = self.boot_messages[self.current_line]
                
                if self.char_index < len(current_msg):
                    self.char_index += 1
                else:
                    # Move to next line
                    self.current_line += 1
                    self.char_index = 0
                    # Add small delay between lines
                    time.sleep(0.1)
                
                self.last_char_time = current_time
            else:
                # Boot sequence complete
                time.sleep(1)  # Brief pause before DOS
                self.boot_complete = True
                return True
        
        return False

    def draw(self):
        self.screen.fill((0, 0, 0))  # Black background
        
        y_offset = 20
        line_height = 16
        
        # Draw completed lines
        for i in range(self.current_line):
            if i < len(self.boot_messages):
                # Random flickering effect
                color = (0, 255, 0) if random.random() > self.flicker_chance else (0, 200, 0)
                text_surface = self.font.render(self.boot_messages[i], False, color)
                self.screen.blit(text_surface, (20, y_offset + i * line_height))
        
        # Draw current line being typed
        if self.current_line < len(self.boot_messages):
            current_msg = self.boot_messages[self.current_line]
            partial_msg = current_msg[:self.char_index]
            
            # Flickering effect for current line
            color = (0, 255, 0) if random.random() > self.flicker_chance else (0, 200, 0)
            text_surface = self.font.render(partial_msg, False, color)
            self.screen.blit(text_surface, (20, y_offset + self.current_line * line_height))
            
            # Draw blinking cursor
            if int(time.time() * 2) % 2:  # Blink every 0.5 seconds
                cursor_x = 20 + self.font.size(partial_msg)[0]
                cursor_y = y_offset + self.current_line * line_height
                pygame.draw.rect(self.screen, (0, 255, 0), (cursor_x, cursor_y, 8, 14))

    def is_complete(self):
        return self.boot_complete