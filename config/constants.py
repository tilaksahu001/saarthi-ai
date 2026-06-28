"""
Saarthi AI V8
config/constants.py

Project-wide constants.
"""

from pathlib import Path

# ==========================================================
# APP INFORMATION
# ==========================================================

APP_NAME = "Saarthi AI"
APP_VERSION = "8.0.0"
APP_AUTHOR = "Tilak"

# ==========================================================
# PROJECT PATHS
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

CONFIG_DIR = PROJECT_ROOT / "config"
CORE_DIR = PROJECT_ROOT / "core"
GUI_DIR = PROJECT_ROOT / "gui"
TOOLS_DIR = PROJECT_ROOT / "tools"
MODELS_DIR = PROJECT_ROOT / "models"
MEMORY_DIR = PROJECT_ROOT / "memory"
DATA_DIR = PROJECT_ROOT / "data"
LOGS_DIR = PROJECT_ROOT / "logs"
PLUGINS_DIR = PROJECT_ROOT / "plugins"

# ==========================================================
# DATA FILES
# ==========================================================

DATABASE_FILE = DATA_DIR / "saarthi.db"

LOG_FILE = LOGS_DIR / "saarthi.log"

SETTINGS_FILE = CONFIG_DIR / "settings.json"

# ==========================================================
# AI MODELS
# ==========================================================

DEFAULT_MODEL = "qwen2.5:1.5b"

FAST_MODEL = "tinyllama"

REASONING_MODEL = "deepseek-r1:1.5b"

# ==========================================================
# GUI
# ==========================================================

WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800

THEME = "dark"

# ==========================================================
# MEMORY
# ==========================================================

MAX_CHAT_HISTORY = 100

MAX_CONTEXT_MESSAGES = 15

# ==========================================================
# FUTURE MODULES
# ==========================================================

VOICE_ENABLED = False

VISION_ENABLED = False

ANDROID_ENABLED = False

PLUGIN_SYSTEM_ENABLED = True