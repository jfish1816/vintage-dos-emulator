# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Development Commands

### Running the Application

#### Using uv (recommended)
```bash
# Run with required dependencies
uv run --with pygame>=2.5.0 python main.py

# Run with optional sound support
uv run --with pygame>=2.5.0 --with numpy python main.py
```

#### Using pip
```bash
python main.py
```

### Installing Dependencies

#### Using uv
```bash
# Dependencies are installed automatically when using uv run
# Or explicitly create a virtual environment:
uv venv
uv pip install pygame>=2.5.0
uv pip install numpy  # Optional for sound
```

#### Using pip
```bash
pip install -r requirements.txt
pip install numpy  # Optional for sound effects
```

### Testing the Application
The project doesn't have automated tests. Test manually by:
1. Running the application (requires display/GUI environment)
2. Verifying boot sequence completes
3. Testing DOS commands: `DIR`, `HELP`, `CLS`, `TIME`, `VER`, `TYPE README.TXT`
4. Running Minesweeper with `RUN MINES.EXE`
5. Running F-16 game with `RUN F16.EXE`
6. Testing game controls:
   - Minesweeper: left/right click, R to restart, ESC to exit
   - F-16: arrow keys (movement), spacebar (shoot), R to restart, ESC to exit

**Note**: This is a GUI application using Pygame and requires a display environment to run.

## Architecture Overview

### State Machine Design
The application uses a simple state machine with four main states:
- **BOOT**: Boot sequence with typing effects and flickering
- **DOS**: Command prompt interface with file system simulation  
- **MINESWEEPER**: Game state with grid-based gameplay
- **F16**: Side-scrolling shooter game with CGA-style graphics

State transitions: Boot → DOS ↔ (Minesweeper | F16) → DOS

### Core Components

#### Main Application (`main.py`)
- **VintageDOSEmulator**: Central coordinator managing state transitions
- **Event handling**: Keyboard/mouse input routing based on current state
- **Sound system**: Optional programmatic beep generation using NumPy
- **Display management**: 640x480 resolution with anti-aliasing disabled

#### Boot Sequence (`src/boot_sequence.py`)
- **BootSequence**: Simulates 1980s BIOS startup with realistic messages
- **Typing effects**: Character-by-character display with flickering simulation
- **Authentic details**: JackOS branding, memory tests, drive detection

#### DOS Prompt (`src/dos_prompt.py`)
- **DOSPrompt**: Command-line interface with scrolling text buffer
- **Command system**: Extensible command dictionary pattern
- **Screen buffer**: Line-based text management with cursor blinking
- **Commands**: DIR, CLS, HELP, RUN, ECHO, TIME, VER, TYPE, EXIT

#### File System (`src/file_system.py`)
- **FileSystem**: Simulated 1980s file structure with 8.3 naming
- **Directory listing**: Authentic DOS DIR command output format
- **File metadata**: Period-appropriate timestamps (1989), realistic file sizes

#### Minesweeper (`src/minesweeper.py`)
- **Minesweeper**: Classic game implementation with DOS-era aesthetics
- **Grid system**: 16x16 with 40 mines, cell state management
- **DOS-style UI**: Limited color palette, 3D button effects
- **Game logic**: Mine placement, cascading reveals, win/lose detection

#### F-16 Game (`src/f16_game.py`)
- **F16Game**: Side-scrolling shooter with authentic CGA 4-color palette
- **Game mechanics**: Player movement, shooting, enemy spawning, collision detection
- **Retro features**: Loading screen with typing effect, programmatic sound effects
- **Visual style**: Chunky pixel graphics, scrolling terrain, simple enemy sprites

### Key Design Patterns

#### Command Pattern (DOS)
Commands are registered in a dictionary and called with arguments:
```python path=null start=null
self.commands = {
    "DIR": self.cmd_dir,
    "CLS": self.cmd_cls,
    # ...
}
```

#### State Pattern (Main Loop)
State-specific update/draw methods:
```python path=null start=null
if self.current_state == self.STATE_DOS:
    self.dos_prompt.update(current_time)
    self.dos_prompt.draw()
```

#### Component Isolation
Each component (boot, DOS, minesweeper) is self-contained with its own event handling and rendering.

### Retro Authenticity Features
- **Visual**: 640x480 VGA resolution, no anti-aliasing, monospace fonts
- **Audio**: Optional programmatic beeps (requires NumPy)
- **Behavior**: Typing effects, screen flickering, authentic error messages
- **Aesthetics**: Green-on-black text, DOS command syntax, 1947-1980 era file timestamps

### Extension Points

#### Adding DOS Commands
Extend `DOSPrompt` class:
```python path=null start=null
def cmd_newcmd(self, args):
    """NEWCMD command description"""
    self.add_line("Command output")

# Register in __init__:
self.commands["NEWCMD"] = self.cmd_newcmd
```

#### Adding Files
Modify the files list in `FileSystem.__init__()`:
```python path=null start=null
{"name": "MYFILE.TXT", "size": 1024, "date": "08-24-89", "time": "3:45p", "type": "text"}
```

#### Adding Games/Programs
1. Create new class similar to `Minesweeper`
2. Add launch logic in `DOSPrompt.cmd_run()`
3. Add new state in main application
4. Handle state transitions

### Development Notes

#### Dependencies
- **Required**: pygame>=2.5.0 (graphics and input)
- **Optional**: numpy (sound generation only)

#### File Structure
```
main.py              # Application entry point and state management
src/
├── boot_sequence.py # Boot screen with typing effects
├── dos_prompt.py    # Command prompt and command processing
├── file_system.py   # Simulated file system with DOS-style output
├── minesweeper.py   # Complete minesweeper game implementation
└── f16_game.py      # F-16 side-scrolling shooter game
```

#### Performance Considerations
- Target: 60 FPS with pygame's clock
- No complex graphics processing required
- Sound generation is CPU-light (simple sine waves)
- Text rendering is the main performance consideration

#### Platform Compatibility
- Cross-platform Python/Pygame
- No external assets required (fonts fallback to system)
- Sound optional (fails gracefully without NumPy)