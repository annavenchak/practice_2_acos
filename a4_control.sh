#!/bin/bash
sleep 100 &
CHILD_PID=$!

echo "Процес запущено (PID: $CHILD_PID). Стан:"
ps -p $CHILD_PID -o pid,stat,comm
echo -e "\nНадсилання SIGSTOP"
kill -STOP $CHILD_PID
sleep 1
ps -p $CHILD_PID -o pid,stat,comm
echo -e "\nНадсилання SIGCONT"
kill -CONT $CHILD_PID
sleep 1
ps -p $CHILD_PID -o pid,stat,comm
echo -e "\nЗавершення процесу (SIGTERM)"
kill -TERM $CHILD_PID
echo "Процес зупинено."
