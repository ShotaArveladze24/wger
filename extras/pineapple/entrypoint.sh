#!/bin/bash
# Pineapple start-up: wger's own entrypoint (database setup, migrations, exercise download, server), plus a
# background job that, once the database is ready, disables the default admin password and attaches the coach's
# curated YouTube videos to the exercises.
cd /home/wger/src
(
    sleep 20
    for _ in $(seq 1 120); do
        if python3 manage.py coach-lockdown >/dev/null 2>&1 \
            && python3 manage.py coach-seed 2>/dev/null | tee /tmp/coach-seed.log | grep -q " 0 exercises not"; then
            cat /tmp/coach-seed.log
            exit 0
        fi
        sleep 30
    done
    echo "coach-seed: exercises still missing after an hour, run: docker compose exec web python3 manage.py coach-seed"
) &
exec /home/wger/entrypoint.sh
