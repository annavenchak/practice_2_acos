import subprocess
import time
import sys
import os

MAX_RESTARTS = 3
restart_count = 0

print(f"[Supervisor] Мій PID: {os.getpid()}")

while restart_count < MAX_RESTARTS:
    print(f"\n[Supervisor] Спроба запуску #{restart_count + 1}...")

    process = subprocess.Popen([sys.executable, "py/worker.py"])

    print(f"[Supervisor] Слідкую за Worker (PID: {process.pid})")

    return_code = process.wait()

    restart_count += 1
    print(f"[Supervisor] Worker завершився з кодом: {return_code}")

    if restart_count < MAX_RESTARTS:
        print("[Supervisor] Перезапуск через 2 секунди...")
        time.sleep(2)

print("\n[Supervisor] Досягнуто ліміт перезапусків (MAX_RESTARTS). Завершення роботи.")
