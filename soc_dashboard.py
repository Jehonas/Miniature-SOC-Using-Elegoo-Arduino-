
import time
import subprocess
import serial
import psutil

ARDUINO_PORT = "COM3"
BAUD_RATE = 9600

POWERSHELL_COMMAND = r"""
$ErrorActionPreference = 'Stop'
try {
    $events = Get-WinEvent -FilterHashtable @{
        LogName = 'Security'
        Id = 4625
        StartTime = (Get-Date).AddMinutes(-10)
    } -ErrorAction Stop

    Write-Output $events.Count
}
catch {
    if ($_.Exception.Message -match 'No events were found') {
        Write-Output '0'
    }
    else {
        Write-Output 'ERROR'
    }
}
"""

def get_failed_logins():
    try:
        result = subprocess.run(
            ["powershell.exe", "-NoProfile", "-Command",
             POWERSHELL_COMMAND],
            capture_output=True,
            text=True,
            timeout=10
        )
        output = result.stdout.strip()

        if output.isdigit():
            return int(output)

        return None
    except Exception:
        return None

def format_bytes(value):
    if value >= 1024 ** 3:
        return f"{value / (1024 ** 3):.1f}GB"
    if value >= 1024 ** 2:
        return f"{value / (1024 ** 2):.1f}MB"
    return f"{value / 1024:.1f}KB"

def send_to_arduino(arduino, line1, line2):
    line1 = line1[:16].ljust(16)
    line2 = line2[:16].ljust(16)
    message = f"{line1}|{line2}\n"
    arduino.write(message.encode("ascii", errors="replace"))

def main():
    print("Starting SOC Dashboard...")

    try:
        arduino = serial.Serial(
            ARDUINO_PORT, BAUD_RATE, timeout=1
        )
        time.sleep(2)
        print("Arduino connected!")
    except serial.SerialException as error:
        print("Could not connect to Arduino.")
        print(error)
        return

    failed_logins = None
    last_security_check = 0

    try:
        while True:
            cpu = psutil.cpu_percent(interval=0.2)
            ram = psutil.virtual_memory().percent
            network = psutil.net_io_counters()

            rx = format_bytes(network.bytes_recv)
            tx = format_bytes(network.bytes_sent)

            if time.time() - last_security_check >= 15:
                failed_logins = get_failed_logins()
                last_security_check = time.time()

            login_text = (
                "Unavailable" if failed_logins is None
                else str(failed_logins)
            )

            pages = [
                ("SOC MONITOR", "Windows 11 ONLINE"),
                ("FAILED LOGINS", f"10m: {login_text}"),
                (f"CPU: {cpu:.0f}%", f"RAM: {ram:.0f}%"),
                ("NETWORK RX", rx),
                ("NETWORK TX", tx)
            ]

            for title, value in pages:
                send_to_arduino(arduino, title, value)
                print(f"{title}: {value}")
                time.sleep(3)

    except KeyboardInterrupt:
        print("\nSOC Dashboard stopped.")
    finally:
        arduino.close()

if __name__ == "__main__":
    main()
