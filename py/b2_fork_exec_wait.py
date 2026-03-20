import os
import sys

pid = os.fork()

if pid == 0:
    print(f"Дитина: PID {os.getpid()}. Виконую перевтілення через exec...")
    os.execlp("bash", "bash", "-c", "echo 'Повідомлення з дочірнього процесу'; exit 7")
    sys.exit(1)

else:
    print(f"Батько: Створено дочірній процес з PID {pid}. Очікування завершення...")
    child_pid, status = os.waitpid(pid, 0)
    exit_code = os.WEXITSTATUS(status)
    print(f"Батько: Дочірній процес {child_pid} завершено.")
    print(f"Батько: Отримано код завершення (exit code) = {exit_code}")

