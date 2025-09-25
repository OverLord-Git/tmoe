#!/usr/bin/env python3
"""
TMOE Modern - Terminal Manager Of Environments
Modernized version optimized for Android/Termux

Author: MiniMax Agent
Version: 2.0.0
"""

__version__ = "2.0.0"
__author__ = "MiniMax Agent"
__email__ = "agent@minimax.chat"
__description__ = "Modern Terminal Manager Of Environments for Android/Termux"

# Core imports
from .core.android_detector import AndroidDetector
from .core.container_manager import ContainerManager
from .core.config_manager import ConfigManager

# UI imports
from .ui.rich_tui import RichTUI
from .ui.touch_interface import TouchInterface

__all__ = [
    "AndroidDetector",
    "ContainerManager", 
    "ConfigManager",
    "RichTUI",
    "TouchInterface",
]
