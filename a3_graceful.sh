#!/bin/bash
cleanup() {
    echo ""
    echo "Отримано сигнал завершення"
    echo "Очищення ресурсів (cleanup)..."
    sleep 1
    echo "Всі ресурси звільнено"
    exit 0
}
trap cleanup SIGINT SIGTERM

echo "Програма запущена. PID: $$"

tick=1
while true; do
    echo "tick=$tick..."
    tick=$((tick + 1))
    sleep 1
done
