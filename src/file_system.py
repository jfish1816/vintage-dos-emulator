import datetime

class FileSystem:
    def __init__(self):
        # Create fake files with 1980s-style names and timestamps
        self.files = [
            {"name": "COMMAND.COM", "size": 25307, "date": "03-17-89", "time": "12:00a", "type": "system"},
            {"name": "CONFIG.SYS", "size": 128, "date": "03-17-89", "time": "12:00a", "type": "config"},
            {"name": "AUTOEXEC.BAT", "size": 256, "date": "03-17-89", "time": "12:00a", "type": "batch"},
            {"name": "MINES.EXE", "size": 15872, "date": "08-24-89", "time": "2:15p", "type": "executable"},
            {"name": "README.TXT", "size": 1024, "date": "08-24-89", "time": "3:45p", "type": "text"},
            {"name": "GAME.BAT", "size": 64, "date": "08-25-89", "time": "10:30a", "type": "batch"},
            {"name": "SYSTEM.INI", "size": 512, "date": "03-17-89", "time": "12:00a", "type": "config"},
            {"name": "EDIT.COM", "size": 413, "date": "03-17-89", "time": "12:00a", "type": "executable"},
        ]
        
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