#!/bin/bash

# Web Dashboard Skill 脚本

DASHBOARD_URL="${DASHBOARD_URL:-http://localhost:3000}"

case "$1" in
    "update_status")
        curl -X POST "$DASHBOARD_URL/api/status" \
            -H "Content-Type: application/json" \
            -d "{\"status\": \"$2\"}"
        ;;
    "add_task")
        curl -X POST "$DASHBOARD_URL/api/tasks" \
            -H "Content-Type: application/json" \
            -d "{\"name\": \"$2\"}"
        ;;
    "complete_task")
        curl -X PUT "$DASHBOARD_URL/api/tasks/$2/complete"
        ;;
    "send_message")
        curl -X POST "$DASHBOARD_URL/api/messages" \
            -H "Content-Type: application/json" \
            -d "{\"content\": \"$2\", \"from\": \"OpenClaw\"}"
        ;;
    "get_stats")
        curl -s "$DASHBOARD_URL/api/stats"
        ;;
    *)
        echo "Usage: $0 {update_status|add_task|complete_task|send_message|get_stats} [args]"
        exit 1
        ;;
esac
