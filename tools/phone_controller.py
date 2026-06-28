import subprocess

class PhoneController:

    def run(self, command: str):

        command = command.lower()

        # OPEN APPS
        if "open whatsapp" in command:
            return self._adb("monkey -p com.whatsapp -c android.intent.category.LAUNCHER 1")

        if "open youtube" in command:
            return self._adb("monkey -p com.google.android.youtube -c android.intent.category.LAUNCHER 1")

        if "open instagram" in command:
            return self._adb("monkey -p com.instagram.android -c android.intent.category.LAUNCHER 1")

        return "Command not supported yet"

    def _adb(self, cmd: str):

        try:
            result = subprocess.run(
                f"adb shell {cmd}",
                shell=True,
                capture_output=True,
                text=True
            )

            if result.returncode == 0:
                return "Phone command executed successfully"
            else:
                return "Failed to execute phone command"

        except Exception as e:
            return str(e)


phone_controller = PhoneController()