import signal
import time
import os
import sys

def handler(signum, frame):
    print(f"\n[Worker {os.getpid()}] Отримано сигнал {signum}. Завершення...")
    sys.exit(0)

signal.signal(signal.SIGINT, handler)
signal.signal(signal.SIGTERM, handler)

print(f"[Worker] Запущено з PID: {os.getpid()}")

tick = 1
try:
    while True:
        print(f"[Worker {os.getpid()}] tick={tick}...")
        tick += 1
        time.sleep(1)
except KeyboardInterrupt:
    sys.exit(0)
