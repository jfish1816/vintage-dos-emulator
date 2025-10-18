import datetime

class FileSystem:
    def __init__(self):
        # Create fake files with 1947-1980 era names and timestamps
        self.files = [
            {"name": "COMMAND.COM", "size": 25307, "date": "03-17-80", "time": "12:00a", "type": "system"},
            {"name": "CONFIG.SYS", "size": 128, "date": "03-17-80", "time": "12:00a", "type": "config"},
            {"name": "AUTOEXEC.BAT", "size": 256, "date": "03-17-80", "time": "12:00a", "type": "batch"},
            {"name": "MINES.EXE", "size": 15872, "date": "08-24-80", "time": "2:15p", "type": "executable"},
            {"name": "F16.EXE", "size": 32768, "date": "12-15-80", "time": "4:30p", "type": "executable"},
            {"name": "README.TXT", "size": 1024, "date": "08-24-80", "time": "3:45p", "type": "text"},
            {"name": "GAME.BAT", "size": 64, "date": "08-25-80", "time": "10:30a", "type": "batch"},
            {"name": "SYSTEM.INI", "size": 512, "date": "03-17-80", "time": "12:00a", "type": "config"},
            {"name": "EDIT.COM", "size": 413, "date": "03-17-80", "time": "12:00a", "type": "executable"},
        ]
        
        # File contents for text files
        self.file_contents = {
            "README.TXT": [
                "JackOS Personal Computer System",
                "Copyright (C) 1947-1980 JackOS Systems",
                "",
                "Welcome to your new JackOS PC!",
                "",
                "This system includes:",
                "- 640KB base memory + 7MB extended",
                "- 20MB hard disk drive",
                "- Floppy disk support",
                "- Built-in Minesweeper game",
                "",
                "Type HELP for available commands.",
                "Type RUN MINES.EXE to play Minesweeper.",
                "",
                "Enjoy your computing experience!",
            ],
            "CONFIG.SYS": [
                "FILES=20",
                "BUFFERS=15",
                "DEVICE=HIMEM.SYS",
                "DEVICE=EMM386.EXE",
            ],
            "AUTOEXEC.BAT": [
                "@ECHO OFF",
                "PATH=C:\\;C:\\DOS",
                "SET TEMP=C:\\TEMP",
                "ECHO JackOS DOS System Ready",
                "ECHO Type HELP for available commands",
            ],
            "GAME.BAT": [
                "@ECHO OFF",
                "RUN MINES.EXE",
            ],
            "SYSTEM.INI": [
                "[system]",
                "display=vga",
                "sound=speaker",
                "memory=8192",
                "[paths]",
                "temp=c:\\temp",
            ],
        }
        
        # Calculate total files and bytes
        self.total_files = len([f for f in self.files if f["type"] != "directory"])
        self.total_bytes = sum(f["size"] for f in self.files)
        self.free_bytes = 15728640  # About 15MB free space
        
    def get_dir_listing(self):
        """Return formatted directory listing like DOS DIR command"""
        lines = []
        
        # Header
        lines.append(" Volume in drive C has no label")
        lines.append(" Directory of C:\\")
        lines.append("")
        
        # Files
        for file_info in self.files:
            # Format: NAME     EXT    SIZE DATE    TIME
            name_parts = file_info["name"].split(".")
            name = name_parts[0].ljust(8)
            ext = name_parts[1].ljust(3) if len(name_parts) > 1 else "   "
            
            size_str = str(file_info["size"]).rjust(8)
            date_str = file_info["date"]
            time_str = file_info["time"].rjust(7)
            
            line = f"{name} {ext} {size_str}  {date_str} {time_str}"
            lines.append(line)
        
        # Footer
        lines.append("")
        lines.append(f"       {self.total_files} File(s) {self.total_bytes:,} bytes")
        lines.append(f"                     {self.free_bytes:,} bytes free")
        
        return lines
    
    def file_exists(self, filename):
        """Check if a file exists in the file system"""
        return any(f["name"].upper() == filename.upper() for f in self.files)
    
    def get_file_info(self, filename):
        """Get information about a specific file"""
        for f in self.files:
            if f["name"].upper() == filename.upper():
                return f
        return None
    
    def get_file_content(self, filename):
        """Get the content of a text file"""
        filename_upper = filename.upper()
        return self.file_contents.get(filename_upper, None)
