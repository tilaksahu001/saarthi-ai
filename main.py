"""
Saarthi AI V8
main.py

Safe startup entry point with system check.
"""

from core.system_health import system_health
from core.logger import logger
from saarthi_gui import app


def start_system():
    status = system_health.run_checks()
    report = system_health.report()

    logger.info(f"System Status: {status}")
    logger.info(f"Healthy: {report['healthy']}")

    if not report["healthy"]:
        logger.warning("System has issues but will continue...")

    print("\n🚀 Saarthi AI Starting...\n")


if __name__ == "__main__":
    start_system()
    app.mainloop()