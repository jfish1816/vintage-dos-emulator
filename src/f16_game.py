import pygame
import random
import time

class F16Game:
    def __init__(self, screen, font):
        self.screen = screen
        self.font = font
        
        # Game settings
        self.SCREEN_WIDTH = 640
        self.SCREEN_HEIGHT = 480
        
        # CGA color palette (authentic 1980s 4-color)
        self.colors = {
            'black': (0, 0, 0),
            'white': (255, 255, 255),
            'cyan': (0, 255, 255),
            'magenta': (255, 0, 255),
            'green': (0, 255, 0),  # For HUD elements
        }
        
        # Game state
        self.game_over = False
        self.score = 0
        self.lives = 2
        self.start_time = None
        self.should_return_to_dos = False
        self.loading_complete = False
        self.loading_start_time = None
        
        # Player settings
        self.player_x = 50
        self.player_y = self.SCREEN_HEIGHT // 2
        self.player_width = 16
        self.player_height = 8
        self.player_speed = 3
        
        # Scrolling background
        self.scroll_x = 0
        self.scroll_speed = 2
        
        # Bullets
        self.bullets = []
        self.bullet_speed = 8
        self.bullet_cooldown = 0
        
        # Enemies
        self.enemies = []
        self.enemy_spawn_timer = 0
        self.enemy_spawn_rate = 120  # frames between spawns
        
        # Ground/terrain
        self.terrain_points = self.generate_terrain()
        
        # Sound effects
        self.setup_sounds()
        
        # Initialize loading screen
        self.loading_messages = [
            "F-16 FIGHTING FALCON v2.1",
            "Copyright (C) 1947-1980 JackOS Systems",
            "",
            "Loading Mission Map...",
            "Initializing HUD Systems...",
            "Loading Weapon Systems...",
            "Mission Ready - Good Luck Pilot!",
        ]
        self.loading_line = 0
        self.loading_char_index = 0
        self.loading_last_time = 0
        
    def generate_terrain(self):
        """Generate simple terrain for background"""
        points = []
        height = self.SCREEN_HEIGHT - 100
        for x in range(0, self.SCREEN_WIDTH + 200, 20):
            height += random.randint(-10, 10)
            height = max(self.SCREEN_HEIGHT - 150, min(self.SCREEN_HEIGHT - 50, height))
            points.append((x, height))
        return points
        
    def setup_sounds(self):
        """Setup retro sound effects"""
        try:
            import numpy as np
            sample_rate = 22050
            
            # Shooting sound - quick beep
            self.shoot_sound = self.generate_tone(1000, 0.1, sample_rate)
            
            # Hit enemy sound - higher pitched beep
            self.hit_sound = self.generate_tone(1500, 0.2, sample_rate)
            
            # Player hit sound - low warning tone
            self.damage_sound = self.generate_tone(300, 0.5, sample_rate)
            
            # Engine sound - continuous low hum (optional)
            self.engine_sound = self.generate_tone(150, 2.0, sample_rate, fade=True)
            
        except ImportError:
            # No numpy available, disable sounds
            self.shoot_sound = None
            self.hit_sound = None
            self.damage_sound = None
            self.engine_sound = None
    
    def generate_tone(self, frequency, duration, sample_rate, fade=False):
        """Generate a simple tone for sound effects"""
        try:
            import numpy as np
            frames = int(duration * sample_rate)
            arr = np.zeros((frames, 2))
            
            for i in range(frames):
                # Generate sine wave
                wave = np.sin(frequency * 2 * np.pi * i / sample_rate)
                
                # Apply fade effect if requested
                if fade:
                    fade_factor = 1.0 - (i / frames)
                    wave *= fade_factor
                    
                arr[i][0] = wave * 0.3  # Left channel
                arr[i][1] = wave * 0.3  # Right channel
            
            return pygame.sndarray.make_sound((arr * 32767).astype(np.int16))
        except:
            return None
    
    def play_sound(self, sound):
        """Play a sound effect if available"""
        try:
            if sound:
                sound.play()
        except:
            pass  # Silently fail if sound doesn't work
        
    def update_loading(self, current_time):
        """Handle loading screen progression"""
        if current_time - self.loading_last_time > 0.1:  # Typing effect
            if self.loading_line < len(self.loading_messages):
                current_msg = self.loading_messages[self.loading_line]
                if self.loading_char_index < len(current_msg):
                    self.loading_char_index += 1
                else:
                    self.loading_line += 1
                    self.loading_char_index = 0
                    time.sleep(0.3)  # Pause between lines
            else:
                # Loading complete after all messages shown
                if current_time - self.loading_start_time > 3:  # Minimum loading time
                    self.loading_complete = True
                    self.start_time = current_time
            
            self.loading_last_time = current_time
            
    def draw_loading(self):
        """Draw loading screen"""
        self.screen.fill(self.colors['black'])
        
        y_offset = 100
        line_height = 20
        
        # Draw completed lines
        for i in range(self.loading_line):
            if i < len(self.loading_messages):
                text = self.loading_messages[i]
                if text:  # Skip empty lines
                    surface = self.font.render(text, False, self.colors['cyan'])
                    self.screen.blit(surface, (50, y_offset + i * line_height))
        
        # Draw current line being typed
        if self.loading_line < len(self.loading_messages):
            current_msg = self.loading_messages[self.loading_line]
            partial_msg = current_msg[:self.loading_char_index]
            if partial_msg:
                surface = self.font.render(partial_msg, False, self.colors['cyan'])
                self.screen.blit(surface, (50, y_offset + self.loading_line * line_height))
                
            # Blinking cursor
            if int(time.time() * 2) % 2:
                cursor_x = 50 + self.font.size(partial_msg)[0]
                cursor_y = y_offset + self.loading_line * line_height
                pygame.draw.rect(self.screen, self.colors['cyan'], (cursor_x, cursor_y, 8, 14))
    
    def handle_keypress(self, event):
        """Handle keyboard input"""
        if event.key == pygame.K_ESCAPE:
            self.should_return_to_dos = True
        elif event.key == pygame.K_r and self.game_over:
            self.reset_game()
            
    def handle_keys(self, keys):
        """Handle continuous key presses"""
        if not self.loading_complete or self.game_over:
            return
            
        # Player movement
        if keys[pygame.K_UP] and self.player_y > 10:
            self.player_y -= self.player_speed
        if keys[pygame.K_DOWN] and self.player_y < self.SCREEN_HEIGHT - self.player_height - 10:
            self.player_y += self.player_speed
        if keys[pygame.K_LEFT] and self.player_x > 10:
            self.player_x -= self.player_speed
        if keys[pygame.K_RIGHT] and self.player_x < 200:  # Don't go too far right
            self.player_x += self.player_speed
            
        # Shooting
        if keys[pygame.K_SPACE] and self.bullet_cooldown <= 0:
            self.fire_bullet()
            self.bullet_cooldown = 10  # Cooldown frames
            
    def fire_bullet(self):
        """Create a new bullet"""
        bullet = {
            'x': self.player_x + self.player_width,
            'y': self.player_y + self.player_height // 2,
            'width': 6,
            'height': 2
        }
        self.bullets.append(bullet)
        
        # Play shooting sound
        self.play_sound(self.shoot_sound)
        
    def spawn_enemy(self):
        """Create a new enemy"""
        enemy_type = random.choice(['plane', 'building', 'helicopter'])
        
        if enemy_type == 'plane':
            enemy = {
                'x': self.SCREEN_WIDTH + 20,
                'y': random.randint(50, self.SCREEN_HEIGHT - 150),
                'width': 20,
                'height': 12,
                'type': 'plane',
                'speed': random.randint(2, 4)
            }
        elif enemy_type == 'building':
            enemy = {
                'x': self.SCREEN_WIDTH + 20,
                'y': self.SCREEN_HEIGHT - 100,
                'width': 16,
                'height': 60,
                'type': 'building',
                'speed': self.scroll_speed
            }
        else:  # helicopter
            enemy = {
                'x': self.SCREEN_WIDTH + 20,
                'y': random.randint(30, 100),
                'width': 24,
                'height': 10,
                'type': 'helicopter',
                'speed': random.randint(1, 3)
            }
            
        self.enemies.append(enemy)
        
    def update_game_objects(self, current_time):
        """Update all game objects"""
        if not self.loading_complete or self.game_over:
            return
            
        # Update bullet cooldown
        if self.bullet_cooldown > 0:
            self.bullet_cooldown -= 1
            
        # Update bullets
        for bullet in self.bullets[:]:
            bullet['x'] += self.bullet_speed
            if bullet['x'] > self.SCREEN_WIDTH:
                self.bullets.remove(bullet)
                
        # Update background scroll
        self.scroll_x -= self.scroll_speed
        if self.scroll_x <= -40:  # Reset scroll for seamless loop
            self.scroll_x = 0
            
        # Spawn enemies
        self.enemy_spawn_timer += 1
        if self.enemy_spawn_timer >= self.enemy_spawn_rate:
            self.spawn_enemy()
            self.enemy_spawn_timer = 0
            # Increase difficulty over time
            if self.enemy_spawn_rate > 60:
                self.enemy_spawn_rate -= 1
                
        # Update enemies
        for enemy in self.enemies[:]:
            enemy['x'] -= enemy['speed']
            if enemy['x'] < -enemy['width']:
                self.enemies.remove(enemy)
                # Bonus points for dodging
                self.score += 10
                
        # Check bullet-enemy collisions
        for bullet in self.bullets[:]:
            for enemy in self.enemies[:]:
                if (bullet['x'] < enemy['x'] + enemy['width'] and
                    bullet['x'] + bullet['width'] > enemy['x'] and
                    bullet['y'] < enemy['y'] + enemy['height'] and
                    bullet['y'] + bullet['height'] > enemy['y']):
                    
                    self.bullets.remove(bullet)
                    self.enemies.remove(enemy)
                    self.score += 50
                    
                    # Play hit sound
                    self.play_sound(self.hit_sound)
                    break
                    
        # Check player-enemy collisions
        player_rect = pygame.Rect(self.player_x, self.player_y, self.player_width, self.player_height)
        for enemy in self.enemies:
            enemy_rect = pygame.Rect(enemy['x'], enemy['y'], enemy['width'], enemy['height'])
            if player_rect.colliderect(enemy_rect):
                self.lives -= 1
                
                # Play damage sound
                self.play_sound(self.damage_sound)
                
                if self.lives <= 0:
                    self.game_over = True
                else:
                    # Brief invincibility after hit
                    self.enemies.remove(enemy)
                break
                
    def draw_player(self):
        """Draw the F-16 fighter"""
        # Simple pixel art F-16 using rectangles
        # Fuselage
        pygame.draw.rect(self.screen, self.colors['white'], 
                        (self.player_x, self.player_y + 3, 12, 2))
        # Wings
        pygame.draw.rect(self.screen, self.colors['cyan'],
                        (self.player_x + 4, self.player_y, 8, 8))
        # Nose
        pygame.draw.rect(self.screen, self.colors['white'],
                        (self.player_x + 12, self.player_y + 3, 4, 2))
                        
    def draw_bullets(self):
        """Draw player bullets"""
        for bullet in self.bullets:
            pygame.draw.rect(self.screen, self.colors['white'],
                           (bullet['x'], bullet['y'], bullet['width'], bullet['height']))
                           
    def draw_enemies(self):
        """Draw enemy objects"""
        for enemy in self.enemies:
            if enemy['type'] == 'plane':
                # Enemy plane - magenta
                pygame.draw.rect(self.screen, self.colors['magenta'],
                               (enemy['x'], enemy['y'] + 4, 16, 4))
                pygame.draw.rect(self.screen, self.colors['magenta'],
                               (enemy['x'] + 4, enemy['y'], 8, 12))
            elif enemy['type'] == 'building':
                # Building - cyan blocks
                pygame.draw.rect(self.screen, self.colors['cyan'],
                               (enemy['x'], enemy['y'], enemy['width'], enemy['height']))
                # Windows
                for i in range(2, enemy['height'] - 4, 8):
                    pygame.draw.rect(self.screen, self.colors['black'],
                                   (enemy['x'] + 2, enemy['y'] + i, 3, 3))
                    pygame.draw.rect(self.screen, self.colors['black'],
                                   (enemy['x'] + 8, enemy['y'] + i, 3, 3))
            else:  # helicopter
                # Helicopter body
                pygame.draw.rect(self.screen, self.colors['magenta'],
                               (enemy['x'] + 4, enemy['y'] + 3, 16, 4))
                # Rotor
                pygame.draw.line(self.screen, self.colors['white'],
                               (enemy['x'], enemy['y']), (enemy['x'] + 24, enemy['y']))
                               
    def draw_terrain(self):
        """Draw scrolling ground terrain"""
        # Shift terrain points for scrolling
        shifted_points = [(x + self.scroll_x, y) for x, y in self.terrain_points]
        
        # Draw terrain as connected lines
        if len(shifted_points) > 1:
            for i in range(len(shifted_points) - 1):
                x1, y1 = shifted_points[i]
                x2, y2 = shifted_points[i + 1]
                if x1 >= -50 and x1 <= self.SCREEN_WIDTH + 50:  # Only draw visible parts
                    pygame.draw.line(self.screen, self.colors['green'], (x1, y1), (x2, y2), 2)
                    # Fill below terrain
                    pygame.draw.line(self.screen, self.colors['green'], 
                                   (x1, y1), (x1, self.SCREEN_HEIGHT), 1)
                    
    def draw_hud(self):
        """Draw heads-up display"""
        # Score
        score_text = f"SCORE: {self.score:06d}"
        surface = self.font.render(score_text, False, self.colors['green'])
        self.screen.blit(surface, (10, 10))
        
        # Lives
        lives_text = f"LIVES: {self.lives}"
        surface = self.font.render(lives_text, False, self.colors['green'])
        self.screen.blit(surface, (10, 30))
        
        # Mission time
        if self.start_time:
            elapsed = int(time.time() - self.start_time)
            time_text = f"TIME: {elapsed:03d}"
            surface = self.font.render(time_text, False, self.colors['green'])
            self.screen.blit(surface, (10, 50))
            
    def draw_game_over(self):
        """Draw game over screen"""
        # Semi-transparent overlay
        overlay = pygame.Surface((self.SCREEN_WIDTH, self.SCREEN_HEIGHT))
        overlay.fill(self.colors['black'])
        overlay.set_alpha(128)
        self.screen.blit(overlay, (0, 0))
        
        # Game over text
        lines = [
            "MISSION FAILED",
            "",
            f"FINAL SCORE: {self.score:06d}",
            "",
            "Press R to restart",
            "Press ESC to return to DOS"
        ]
        
        y_start = self.SCREEN_HEIGHT // 2 - len(lines) * 10
        for i, line in enumerate(lines):
            if line:
                surface = self.font.render(line, False, self.colors['white'])
                rect = surface.get_rect()
                rect.centerx = self.SCREEN_WIDTH // 2
                rect.y = y_start + i * 20
                self.screen.blit(surface, rect)
                
    def reset_game(self):
        """Reset game to initial state"""
        self.game_over = False
        self.score = 0
        self.lives = 2
        self.player_x = 50
        self.player_y = self.SCREEN_HEIGHT // 2
        self.bullets = []
        self.enemies = []
        self.enemy_spawn_timer = 0
        self.enemy_spawn_rate = 120
        self.bullet_cooldown = 0
        self.scroll_x = 0
        self.start_time = time.time()
        
    def update(self, current_time):
        """Main update method"""
        if not self.loading_complete:
            if self.loading_start_time is None:
                self.loading_start_time = current_time
            self.update_loading(current_time)
        else:
            self.update_game_objects(current_time)
            
    def draw(self):
        """Main draw method"""
        if not self.loading_complete:
            self.draw_loading()
        else:
            # Clear screen with black
            self.screen.fill(self.colors['black'])
            
            # Draw game objects
            self.draw_terrain()
            self.draw_enemies()
            self.draw_bullets()
            self.draw_player()
            self.draw_hud()
            
            if self.game_over:
                self.draw_game_over()
                
    def should_return_to_dos_prompt(self):
        """Check if game should return to DOS"""
        return self.should_return_to_dos