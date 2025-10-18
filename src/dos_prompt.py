import pygame
import time
from .file_system import FileSystem

class DOSPrompt:
    def __init__(self, screen, font):
        self.screen = screen
        self.font = font
        self.file_system = FileSystem()
        
        # Screen buffer for text display
        self.lines = []
        self.max_lines = 28  # Approximate for 640x480
        self.current_input = ""
        self.prompt = "C:\\>"
        
        # Cursor blink timing
        self.cursor_blink_time = 0
        self.cursor_visible = True
        
        # Initialize with welcome message
        self.lines.append("")
        self.lines.append("JackOS DOS Version 3.30")
        self.lines.append("(C) Copyright JackOS Systems 1947-1980")
        self.lines.append("")
        
        # Commands
        self.commands = {
            "DIR": self.cmd_dir,
            "CLS": self.cmd_cls,
            "HELP": self.cmd_help,
            "RUN": self.cmd_run,
            "ECHO": self.cmd_echo,
            "TIME": self.cmd_time,
            "VER": self.cmd_ver,
            "TYPE": self.cmd_type,
            "EXIT": self.cmd_exit,
        }
        
        self.should_launch_minesweeper = False
        self.should_launch_f16_flag = False

    def handle_keypress(self, event):
        """Handle keyboard input for the DOS prompt"""
        if event.key == pygame.K_RETURN:
            # Process command
            full_line = self.prompt + self.current_input
            self.add_line(full_line)
            
            if self.current_input.strip():
                self.process_command(self.current_input.strip())
            
            self.current_input = ""
            
        elif event.key == pygame.K_BACKSPACE:
            if self.current_input:
                self.current_input = self.current_input[:-1]
                
        elif event.unicode and event.unicode.isprintable():
            # Add printable characters
            self.current_input += event.unicode.upper()

    def process_command(self, command_line):
        """Process a DOS command"""
        parts = command_line.split()
        if not parts:
            return
            
        cmd = parts[0].upper()
        args = parts[1:] if len(parts) > 1 else []
        
        if cmd in self.commands:
            self.commands[cmd](args)
        else:
            self.add_line(f"Bad command or file name: {cmd}")

    def add_line(self, text):
        """Add a line to the screen buffer"""
        self.lines.append(text)
        
        # Keep only the last max_lines
        if len(self.lines) > self.max_lines:
            self.lines = self.lines[-self.max_lines:]

    def cmd_dir(self, args):
        """DIR command - list files"""
        dir_lines = self.file_system.get_dir_listing()
        for line in dir_lines:
            self.add_line(line)

    def cmd_cls(self, args):
        """CLS command - clear screen"""
        self.lines = []

    def cmd_help(self, args):
        """HELP command - show available commands"""
        self.add_line("Available commands:")
        self.add_line("")
        self.add_line("DIR        - Display directory contents")
        self.add_line("CLS        - Clear the screen")
        self.add_line("HELP       - Display this help message")
        self.add_line("RUN <file> - Run a program file")
        self.add_line("ECHO <msg> - Display a message")
        self.add_line("TIME       - Display current system time")
        self.add_line("VER        - Display DOS version")
        self.add_line("TYPE <file> - Display contents of a text file")
        self.add_line("EXIT       - Exit the system")

    def cmd_run(self, args):
        """RUN command - execute a program"""
        if not args:
            self.add_line("Usage: RUN <filename>")
            return
            
        filename = args[0].upper()
        
        if filename == "MINES.EXE":
            self.add_line("Loading Minesweeper...")
            self.should_launch_minesweeper = True
        elif filename == "F16.EXE":
            self.add_line("Starting F-16 Fighting Falcon...")
            self.should_launch_f16_flag = True
        elif self.file_system.file_exists(filename):
            # Fake execution for other files
            self.add_line(f"Executing {filename}...")
            self.add_line("Program terminated.")
        else:
            self.add_line(f"File not found: {filename}")

    def cmd_echo(self, args):
        """ECHO command - display message"""
        if args:
            message = " ".join(args)
            self.add_line(message)
        else:
            self.add_line("ECHO is ON")

    def cmd_time(self, args):
        """TIME command - display current time"""
        current_time = time.strftime("%I:%M:%S %p")
        current_date = time.strftime("%a %m/%d/%Y")
        self.add_line(f"Current time is {current_time}")
        self.add_line(f"Current date is {current_date}")

    def cmd_ver(self, args):
        """VER command - display version"""
        self.add_line("JackOS DOS Version 3.30")
    
    def cmd_type(self, args):
        """TYPE command - display file contents"""
        if not args:
            self.add_line("Usage: TYPE <filename>")
            return
            
        filename = args[0].upper()
        
        if not self.file_system.file_exists(filename):
            self.add_line(f"File not found: {filename}")
            return
            
        file_info = self.file_system.get_file_info(filename)
        if file_info and file_info.get("type") not in ["text", "batch", "config"]:
            self.add_line(f"Cannot display {filename} - not a text file")
            return
            
        # Get and display file content
        content = self.file_system.get_file_content(filename)
        if content:
            for line in content:
                self.add_line(line)
        else:
            self.add_line(f"Error reading file: {filename}")

    def cmd_exit(self, args):
        """EXIT command - exit system"""
        self.add_line("System halted.")
        pygame.quit()
        exit()

    def update(self, current_time):
        """Update cursor blinking"""
        if current_time - self.cursor_blink_time > 0.5:
            self.cursor_visible = not self.cursor_visible
            self.cursor_blink_time = current_time

    def draw(self):
        """Draw the DOS prompt interface"""
        self.screen.fill((0, 0, 0))  # Black background
        
        y_offset = 10
        line_height = 16
        
        # Draw existing lines
        for i, line in enumerate(self.lines):
            if line:  # Skip empty lines for proper spacing
                text_surface = self.font.render(line, False, (0, 255, 0))
            else:
                text_surface = self.font.render(" ", False, (0, 255, 0))  # Empty line
            self.screen.blit(text_surface, (10, y_offset + i * line_height))
        
        # Draw current prompt and input
        current_y = y_offset + len(self.lines) * line_height
        prompt_text = self.prompt + self.current_input
        text_surface = self.font.render(prompt_text, False, (0, 255, 0))
        self.screen.blit(text_surface, (10, current_y))
        
        # Draw blinking cursor
        if self.cursor_visible:
            cursor_x = 10 + self.font.size(prompt_text)[0]
            pygame.draw.rect(self.screen, (0, 255, 0), (cursor_x, current_y, 8, 14))

    def should_launch_mines(self):
        """Check if minesweeper should be launched"""
        if self.should_launch_minesweeper:
            self.should_launch_minesweeper = False
            return True
        return False
    
    def should_launch_f16(self):
        """Check if F16 game should be launched"""
        if self.should_launch_f16_flag:
            self.should_launch_f16_flag = False
            return True
        return False
