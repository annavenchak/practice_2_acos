import signal
import time
import sys
import os

stop_requested = False

def signal_handler(signum, frame):
    """Обробник сигналу: лише встановлює прапорець зупинки"""
    global stop_requested
    print(f"\n[Отримано сигнал {signum}] Запит на завершення...")
    stop_requested = True

signal.signal(signal.SIGINT, signal_handler)
signal.signal(signal.SIGTERM, signal_handler)

print(f"Програма запущена. PID: {os.getpid()}")
print("Очікування сигналу (Ctrl+C або kill)...")

tick_count = 1

try:
    while not stop_requested:
        print(f"tick={tick_count}...")
        tick_count += 1
        time.sleep(1)

    print("Початок cleanup")
    time.sleep(1)
    print("Очищення завершено. Програма виходить.")
    sys.exit(0)

except Exception as e:
    print(f"Виникла помилка: {e}")
    sys.exit(1)
