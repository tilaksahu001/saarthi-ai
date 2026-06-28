"""
Saarthi AI V8 - System Health Monitor
"""

import os
import platform
import psutil
from datetime import datetime


class SystemHealth:

    def get_cpu_usage(self):
        return psutil.cpu_percent(interval=1)

    def get_ram_usage(self):
        memory = psutil.virtual_memory()
        return {
            "total": memory.total,
            "used": memory.used,
            "percent": memory.percent
        }

    def get_disk_usage(self):
        disk = psutil.disk_usage('/')
        return {
            "total": disk.total,
            "used": disk.used,
            "percent": disk.percent
        }

    def get_system_info(self):
        return {
            "os": platform.system(),
            "os_version": platform.version(),
            "machine": platform.machine(),
            "processor": platform.processor(),
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

    def run_check(self):
        return {
            "cpu": self.get_cpu_usage(),
            "ram": self.get_ram_usage(),
            "disk": self.get_disk_usage(),
            "system": self.get_system_info()
        }


system_health = SystemHealth()