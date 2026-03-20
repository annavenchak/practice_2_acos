#!/bin/bash
(
  sleep 2
  exit 7
) &
CHILD_PID=$!

echo "Батько: запустив дитину з PID $CHILD_PID"
echo "Батько: чекаю на завершення..."
wait $CHILD_PID
EXIT_CODE=$?

echo "Батько: дитина завершилась. Exit code = $EXIT_CODE"
