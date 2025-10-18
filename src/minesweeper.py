import pygame
import random
import time

class Minesweeper:
    def __init__(self, screen, font):
        self.screen = screen
        self.font = font
        
        # Game settings
        self.grid_width = 16
        self.grid_height = 16
        self.num_mines = 40
        self.cell_size = 20
        
        # Colors (limited DOS-era palette)
        self.colors = {
            'background': (192, 192, 192),  # Light gray
            'cell': (192, 192, 192),
            'cell_pressed': (128, 128, 128),
            'mine': (255, 0, 0),
            'flag': (255, 255, 0),
            'text': (0, 0, 0),
            'border_raised': (255, 255, 255),
            'border_lowered': (64, 64, 64)
        }
        
        # Game state
        self.game_over = False
        self.game_won = False
        self.first_click = True
        self.mines_remaining = self.num_mines
        self.start_time = None
        self.game_time = 0
        
        # Initialize grid
        self.reset_game()
        
        # UI positioning
        self.grid_x = 50
        self.grid_y = 80
        
        self.should_return_to_dos = False

    def reset_game(self):
        """Reset the game to initial state"""
        # Create grid: 0=empty, -1=mine, 1-8=adjacent mine count
        self.grid = [[0 for _ in range(self.grid_width)] for _ in range(self.grid_height)]
        
        # Cell states: 0=hidden, 1=revealed, 2=flagged
        self.cell_states = [[0 for _ in range(self.grid_width)] for _ in range(self.grid_height)]
        
        self.game_over = False
        self.game_won = False
        self.first_click = True
        self.mines_remaining = self.num_mines
        self.start_time = None
        self.game_time = 0

    def place_mines(self, first_click_row, first_click_col):
        """Place mines on the grid, avoiding the first clicked cell"""
        mines_placed = 0
        while mines_placed < self.num_mines:
            row = random.randint(0, self.grid_height - 1)
            col = random.randint(0, self.grid_width - 1)
            
            # Don't place mine on first click or if already a mine
            if (row == first_click_row and col == first_click_col) or self.grid[row][col] == -1:
                continue
                
            self.grid[row][col] = -1
            mines_placed += 1
        
        # Calculate adjacent mine counts
        for row in range(self.grid_height):
            for col in range(self.grid_width):
                if self.grid[row][col] != -1:
                    count = 0
                    for dr in [-1, 0, 1]:
                        for dc in [-1, 0, 1]:
                            if dr == 0 and dc == 0:
                                continue
                            nr, nc = row + dr, col + dc
                            if 0 <= nr < self.grid_height and 0 <= nc < self.grid_width:
                                if self.grid[nr][nc] == -1:
                                    count += 1
                    self.grid[row][col] = count

    def handle_click(self, pos, right_click=False):
        """Handle mouse clicks on the game grid"""
        if self.game_over:
            return
            
        # Convert screen coordinates to grid coordinates
        grid_x, grid_y = pos[0] - self.grid_x, pos[1] - self.grid_y
        
        if grid_x < 0 or grid_y < 0:
            return
            
        col = grid_x // self.cell_size
        row = grid_y // self.cell_size
        
        if row >= self.grid_height or col >= self.grid_width:
            return
            
        if right_click:
            # Flag/unflag cell
            if self.cell_states[row][col] == 0:
                self.cell_states[row][col] = 2  # Flag
                self.mines_remaining -= 1
            elif self.cell_states[row][col] == 2:
                self.cell_states[row][col] = 0  # Unflag
                self.mines_remaining += 1
        else:
            # Left click - reveal cell
            if self.cell_states[row][col] != 0:  # Already revealed or flagged
                return
                
            if self.first_click:
                self.first_click = False
                self.place_mines(row, col)
                self.start_time = time.time()
                
            self.reveal_cell(row, col)

    def reveal_cell(self, row, col):
        """Reveal a cell and potentially cascade"""
        if (row < 0 or row >= self.grid_height or col < 0 or col >= self.grid_width or
            self.cell_states[row][col] == 1):
            return
            
        self.cell_states[row][col] = 1  # Reveal
        
        if self.grid[row][col] == -1:
            # Hit a mine - game over
            self.game_over = True
            # Reveal all mines
            for r in range(self.grid_height):
                for c in range(self.grid_width):
                    if self.grid[r][c] == -1:
                        self.cell_states[r][c] = 1
        elif self.grid[row][col] == 0:
            # Empty cell - cascade to adjacent cells
            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    if dr == 0 and dc == 0:
                        continue
                    self.reveal_cell(row + dr, col + dc)
        
        # Check for win condition
        self.check_win()

    def check_win(self):
        """Check if the player has won"""
        for row in range(self.grid_height):
            for col in range(self.grid_width):
                if self.grid[row][col] != -1 and self.cell_states[row][col] == 0:
                    return  # Still unrevealed non-mine cells
        
        self.game_won = True
        self.game_over = True

    def handle_keypress(self, event):
        """Handle keyboard input"""
        if event.key == pygame.K_r and self.game_over:
            self.reset_game()
        elif event.key == pygame.K_ESCAPE:
            self.should_return_to_dos = True

    def update(self, current_time):
        """Update game state"""
        if self.start_time and not self.game_over:
            self.game_time = int(current_time - self.start_time)

    def draw_cell(self, row, col, x, y):
        """Draw a single cell"""
        cell_state = self.cell_states[row][col]
        cell_value = self.grid[row][col]
        
        rect = pygame.Rect(x, y, self.cell_size, self.cell_size)
        
        if cell_state == 0:  # Hidden
            # Draw raised 3D effect
            pygame.draw.rect(self.screen, self.colors['cell'], rect)
            pygame.draw.line(self.screen, self.colors['border_raised'], 
                           (x, y), (x + self.cell_size - 1, y))
            pygame.draw.line(self.screen, self.colors['border_raised'], 
                           (x, y), (x, y + self.cell_size - 1))
            pygame.draw.line(self.screen, self.colors['border_lowered'], 
                           (x + self.cell_size - 1, y), (x + self.cell_size - 1, y + self.cell_size - 1))
            pygame.draw.line(self.screen, self.colors['border_lowered'], 
                           (x, y + self.cell_size - 1), (x + self.cell_size - 1, y + self.cell_size - 1))
            
        elif cell_state == 2:  # Flagged
            pygame.draw.rect(self.screen, self.colors['cell'], rect)
            # Draw flag
            flag_text = self.font.render("F", False, self.colors['flag'])
            text_rect = flag_text.get_rect(center=(x + self.cell_size // 2, y + self.cell_size // 2))
            self.screen.blit(flag_text, text_rect)
            
        else:  # Revealed
            pygame.draw.rect(self.screen, self.colors['cell_pressed'], rect)
            pygame.draw.rect(self.screen, self.colors['border_lowered'], rect, 1)
            
            if cell_value == -1:  # Mine
                mine_text = self.font.render("*", False, self.colors['mine'])
                text_rect = mine_text.get_rect(center=(x + self.cell_size // 2, y + self.cell_size // 2))
                self.screen.blit(mine_text, text_rect)
            elif cell_value > 0:  # Number
                num_colors = [
                    (0, 0, 255),    # 1 - blue
                    (0, 128, 0),    # 2 - green
                    (255, 0, 0),    # 3 - red
                    (128, 0, 128),  # 4 - purple
                    (128, 0, 0),    # 5 - maroon
                    (0, 128, 128),  # 6 - teal
                    (0, 0, 0),      # 7 - black
                    (128, 128, 128) # 8 - gray
                ]
                color = num_colors[min(cell_value - 1, 7)]
                num_text = self.font.render(str(cell_value), False, color)
                text_rect = num_text.get_rect(center=(x + self.cell_size // 2, y + self.cell_size // 2))
                self.screen.blit(num_text, text_rect)

    def draw(self):
        """Draw the entire minesweeper interface"""
        self.screen.fill(self.colors['background'])
        
        # Title
        title_text = self.font.render("MINESWEEPER", False, self.colors['text'])
        self.screen.blit(title_text, (20, 20))
        
        # Status
        mines_text = self.font.render(f"Mines: {self.mines_remaining:03d}", False, self.colors['text'])
        time_text = self.font.render(f"Time: {self.game_time:03d}", False, self.colors['text'])
        self.screen.blit(mines_text, (20, 45))
        self.screen.blit(time_text, (150, 45))
        
        # Draw grid
        for row in range(self.grid_height):
            for col in range(self.grid_width):
                x = self.grid_x + col * self.cell_size
                y = self.grid_y + row * self.cell_size
                self.draw_cell(row, col, x, y)
        
        # Game over messages
        if self.game_over:
            if self.game_won:
                msg = "YOU WIN! Press R to restart or ESC to return to DOS"
            else:
                msg = "GAME OVER! Press R to restart or ESC to return to DOS"
            
            msg_text = self.font.render(msg, False, self.colors['text'])
            msg_rect = msg_text.get_rect(center=(320, 450))
            self.screen.blit(msg_text, msg_rect)
        else:
            # Instructions
            instr = "Left click: reveal, Right click: flag, ESC: return to DOS"
            instr_text = self.font.render(instr, False, self.colors['text'])
            self.screen.blit(instr_text, (20, 450))

    def should_return_to_dos_prompt(self):
        """Check if we should return to DOS"""
        if self.should_return_to_dos:
            self.should_return_to_dos = False
            return True
        return False