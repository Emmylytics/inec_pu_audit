"""
====================================================
INEC Polling Unit Audit Tool Configuration
====================================================
"""

from pathlib import Path

# ==================================================
# PROJECT PATHS
# ==================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data"

REPORTS_DIR = PROJECT_ROOT / "reports"
STATE_REPORTS_DIR = REPORTS_DIR / "states"

LOG_DIR = PROJECT_ROOT / "logs"
CHECKPOINT_DIR = PROJECT_ROOT / "checkpoints"

# ==================================================
# CREATE REQUIRED FOLDERS
# ==================================================

for folder in (
    DATA_DIR,
    REPORTS_DIR,
    STATE_REPORTS_DIR,
    LOG_DIR,
    CHECKPOINT_DIR,
):
    folder.mkdir(parents=True, exist_ok=True)

# ==================================================
# OUTPUT FILES
# ==================================================

CHECKPOINT_FILE = CHECKPOINT_DIR / "audit_checkpoint.csv"
LOG_FILE = LOG_DIR / "audit.log"

# ==================================================
# WEBSITE
# ==================================================

BASE_URL = "https://www.inecnigeria.org/polling-units/"

# ==================================================
# BROWSER
# ==================================================

HEADLESS = False

WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 900

# ==================================================
# SCRAPER
# ==================================================

MAX_RETRIES = 3
PAGE_LOAD_TIMEOUT = 120
ELEMENT_WAIT = 90
CHECKPOINT_INTERVAL = 100

# ==================================================
# REPORT
# ==================================================

EXCEL_SHEET_NAME = "Ward Audit"
SUMMARY_SHEET_NAME = "Summary"

# ==================================================
# PAGE ELEMENTS
# ==================================================

STATE_DROPDOWN = "statePoll"
LGA_DROPDOWN = "lgaPoll"
WARD_DROPDOWN = "wardPoll"

SEARCH_BUTTON = "search_poll_btn"
RESULT_COUNT = "row_count"