import subprocess, json, time, re, os, colorama, threading, sys, itertools, glob, platform

from pathlib import Path
from datetime import datetime
from colorama import init, Fore, Style

from src.modules.scanner import scan_disk_top_level
from src.modules.monitor import monitor_drive, list_usb
# from src.modules.cpu_info import get_cpu_info

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "src", "data")

def get_os():
    os_name = platform.system().lower()
    
    if os_name == "windows":
        return "windows"
    elif os_name == "linux":
        return "linux"
    else:
        return "unknown"

class Main():
    def __init__(self) -> None:
        self.error_ascii = r"""
 (╯°□°）╯︵ ┻━┻
"""
        self._loading = False
        init(autoreset=True)
        current_os = get_os()
        print(current_os)
        if current_os == "linux":
            list = list_usb()
            print(list)
            

def main():
    app = Main()


if __name__ == "__main__":
    main()

        

        
        
