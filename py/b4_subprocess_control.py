import subprocess
import signal
import time
import os

process = subprocess.Popen(["sleep", "100"])
pid = process.pid

print(f"Процес запущено. PID: {pid}")

def print_status(message):
    print(f"\n--- {message} ---")
    subprocess.run(["ps", "-p", str(pid), "-o", "pid,stat,comm"])

print_status("Початковий стан")

print("\nНадсилаю SIGSTOP (Пауза)...")
process.send_signal(signal.SIGSTOP)
time.sleep(1)
print_status("Стан після SIGSTOP (має бути T)")

print("\nНадсилаю SIGCONT (Відновити)...")
process.send_signal(signal.SIGCONT)
time.sleep(1)
print_status("Стан після SIGCONT (має бути S)")

print("\nЗавершую процес через terminate()...")
process.terminate()

return_code = process.wait()
print(f"\nПроцес завершено. Return code = {return_code}")
