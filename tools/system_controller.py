import os
import subprocess
from core.logger import logger


class SystemController:

    def open_app(self, app_name: str):

        try:
            app_name = app_name.lower()

            logger.info(f"Opening app: {app_name}")

            if "notepad" in app_name:
                os.system("notepad")

            elif "chrome" in app_name:
                os.system("start chrome")

            elif "calculator" in app_name:
                os.system("calc")

            else:
                return "App not supported"

            return f"Opened {app_name}"

        except Exception as e:
            logger.error(f"System error: {e}")
            return "Failed to open app"


system_controller = SystemController()