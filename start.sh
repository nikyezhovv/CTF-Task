#!/bin/bash

uvicorn public_api:app --host 0.0.0.0 --port 80 &
pid1=$!

uvicorn admin_api:app --host 0.0.0.0 --port 1337 &
pid2=$!

wait -n
exit_code=$?

kill $pid1 $pid2 2>/dev/null
wait 2>/dev/null

exit $exit_code