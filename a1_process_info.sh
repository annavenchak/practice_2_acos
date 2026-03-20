#!/bin/bash
echo "Мій PID: $$"
echo "PID мого батька (PPID): $PPID"
echo "Деталі через ps"
ps -p $$ -o pid,ppid,stat,ni,comm

