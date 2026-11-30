#!/usr/bin/env bash

INTERVAL="${1:-10}"

while true; do
    sleep "$INTERVAL"
    python3 water_lock.py
done
