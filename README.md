# Vintage DOS Emulator

A faithful recreation of a 1980s personal computer experience, complete with boot sequence, DOS-style command prompt, and classic Minesweeper game. Built with Python and Pygame.

## Features

### 🖥️ Authentic Boot Sequence
- BIOS-style startup screen with memory check
- Disk drive loading simulation
- Flickering text effects for authentic feel
- TechCore branding (fictional 1980s computer company)

### 💻 DOS Command Prompt
- Green-on-black text interface
- Authentic DOS-style prompt (`C:\>`)
- Support for classic DOS commands:
  - `DIR` - List directory contents
  - `CLS` - Clear screen
  - `HELP` - Show available commands
  - `RUN <filename>` - Execute programs
  - `ECHO <message>` - Display text
  - `TIME` - Show current date/time
  - `VER` - Display DOS version
  - `EXIT` - Exit the system

### 🎮 Minesweeper Game
- Launch with `RUN MINES.EXE` command
- DOS-era style graphics with limited color palette
- Classic minesweeper gameplay
- 16x16 grid with 40 mines
- Return to DOS prompt when finished

### 🎨 Retro Aesthetics
- 640x480 resolution for authentic feel
- Pixel-perfect monospace fonts
- No anti-aliasing for chunky, rasterized look
- Green monochrome text on black background
- 1980s-style file timestamps and names

### 🔊 Sound Effects (Optional)
- Boot beep on startup
- Key click sounds when typing
- Programmatically generated retro sounds

## Requirements

- Python 3.7 or higher
- Pygame 2.5.0 or higher
- NumPy (optional, for sound effects)

## Installation

1. Clone or download this repository:
   ```bash
   git clone <repository-url>
   cd vintage-dos-emulator
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

   For sound effects, also install NumPy:
   ```bash
   pip install numpy
   ```

## Usage

Run the emulator:
```bash
python main.py
```

### Getting Started
1. Watch the boot sequence complete
2. Try these commands at the DOS prompt:
   - `HELP` - See all available commands
   - `DIR` - List files in the directory
   - `RUN MINES.EXE` - Play Minesweeper
   - `TIME` - Check the current time
   - `CLS` - Clear the screen

### Playing Minesweeper
- Left click to reveal cells
- Right click to flag potential mines
- Press `R` to restart after game over
- Press `ESC` to return to DOS

## File Structure

```
vintage-dos-emulator/
├── main.py              # Main application entry point
├── requirements.txt     # Python dependencies
├── README.md           # This file
├── src/                # Source code directory
│   ├── __init__.py     # Package initialization
│   ├── boot_sequence.py    # Boot screen implementation
│   ├── dos_prompt.py       # DOS command prompt
│   ├── file_system.py      # Fake file system
│   └── minesweeper.py      # Minesweeper game
└── assets/             # Asset directories (for future use)
    ├── fonts/
    └── sounds/
```

## Technical Details

### Architecture
- **State Machine**: Boot → DOS → Minesweeper → DOS
- **Event-Driven**: Handles keyboard and mouse input appropriately for each state
- **Modular Design**: Each component (boot, DOS, minesweeper) is self-contained

### Retro Authenticity Features
- **Resolution**: 640x480 (standard VGA resolution from the era)
- **Color Palette**: Limited colors matching 1980s displays
- **Typography**: Monospace fonts without anti-aliasing
- **File System**: Realistic 1980s file names and 8.3 format
- **Timestamps**: Period-appropriate date formats

### Easter Eggs
- The boot sequence includes fictional "TechCore" branding
- File timestamps are set to 1989
- Hidden commands and realistic error messages
- Authentic DOS version number (3.30)

## Customization

### Adding New Commands
Add commands by extending the `DOSPrompt` class in `src/dos_prompt.py`:

```python
def cmd_mycmd(self, args):
    \"\"\"MYCMD command - does something cool\"\"\"
    self.add_line("This is my custom command!")

# Then add to self.commands dictionary:
self.commands["MYCMD"] = self.cmd_mycmd
```

### Adding Files to Directory
Modify the file list in `src/file_system.py`:

```python
{\"name\": \"MYFILE.TXT\", \"size\": 1024, \"date\": \"08-24-89\", 
 \"time\": \"3:45p\", \"type\": \"text\"}
```

### Customizing Boot Sequence
Edit the boot messages in `src/boot_sequence.py`:

```python
self.boot_messages = [
    \"My Custom BIOS v1.0\",
    \"Your custom boot message here...\",
    # ... more messages
]
```

## Troubleshooting

### No Sound
- Install NumPy: `pip install numpy`
- Sound is optional and the program runs fine without it

### Font Issues
- The program uses fallback fonts if custom fonts aren't available
- On some systems, the default font may look different

### Performance
- The program is designed to run at 60 FPS
- On very old hardware, you might experience slowdowns

## Known Limitations

- No actual file system operations (all files are simulated)
- Limited DOS command set compared to real DOS
- Minesweeper is the only executable game
- No sound file support (only programmatically generated sounds)

## Contributing

Feel free to contribute by:
- Adding more DOS commands
- Implementing additional retro games
- Improving the visual authenticity
- Adding more sound effects
- Creating custom retro fonts

## License

This project is for educational and entertainment purposes. Feel free to modify and distribute.

## Acknowledgments

Inspired by:
- MS-DOS and PC-DOS operating systems
- 1980s personal computers (IBM PC, Commodore, etc.)
- Classic Windows Minesweeper
- Retro computing enthusiasts

---

**TechCore Systems - \"Computing for Tomorrow, Today!\"** (1987-1989) 🖥️