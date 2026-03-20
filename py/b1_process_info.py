import os
import subprocess

my_pid = os.getpid()
parent_pid = os.getppid()

print(f"Python: Мій PID = {my_pid}")
print(f"Python: PID мого батька (PPID) = {parent_pid}")

print("\nВиклик системної команди ps через Python")
subprocess.run(["ps", "-p", str(my_pid), "-o", "pid,ppid,stat,ni,comm"])
