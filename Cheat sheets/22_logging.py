"""
TOPIC: Logging
WHAT:  Messages with severity levels
USE:   Debugging and tracing, instead of print

Unlike print, logs have levels, can go to files and can be turned down
without deleting code.
"""
import logging, sys

# === 1. SETUP (once, at program start) ===
# Decides what is shown, its format and where it goes.
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s %(name)s: %(message)s",
    stream=sys.stdout,
    force=True,
)
log = logging.getLogger("app")

# === 2. LEVELS (low to high) ===
# debug: details, info: normal progress, warning: check it, error: something
# failed.
log.debug("hidden, below INFO")
log.info("started")           # prints INFO app: started
log.warning("disk %s%%", 90)  # prints WARNING app: disk 90%
log.error("failed")           # prints ERROR app: failed
log.critical("stopping")      # prints CRITICAL app: stopping

# === 3. EXCEPTIONS ===
# Keeps the traceback, so you can see where it failed.
# exception(): error plus traceback, use inside except
try:
    1 / 0
except ZeroDivisionError:
    log.exception("math")

# === 4. LOG TO A FILE ===
# Useful for CI runs, where you read results later.
# logging.basicConfig(filename="app.log", level=logging.DEBUG)

# === 5. GOTCHAS ===
# Without setup, info and debug messages are not shown
