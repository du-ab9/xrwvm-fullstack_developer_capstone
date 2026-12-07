#!/bin/bash
# Starts MongoDB + Express (3030), the sentiment service (5050) and Django (8000) in the lab
cd "$(dirname "$0")/server" || exit 1
ROOT=$PWD
printf 'frontend/node_modules\ndb.sqlite3\ndatabase\n' > .dockerignore

echo "### 1/4 Database and Express"
docker rm -f mongo_db api sentiment >/dev/null 2>&1
docker network create dealer_net >/dev/null 2>&1
docker run -d --name mongo_db --network dealer_net mongo:latest
docker build -q -t nodeapp database || exit 1
sleep 8
docker run -d --name api --network dealer_net --restart always -p 3030:3030 nodeapp

echo "### 2/4 Sentiment service"
docker build -q -t senti djangoapp/microservices || exit 1
docker run -d --name sentiment -p 5050:5000 senti

echo "### 3/4 React (takes a few minutes)"
cd frontend && npm install --no-audit --no-fund && CI=false npm run build || exit 1
cd "$ROOT"

echo "### 4/4 Django"
printf 'backend_url=http://localhost:3030\nsentiment_analyzer_url=http://localhost:5050/\n' > djangoapp/.env
PY=$(head -1 "$(command -v pip)" | sed 's/^#!//'); [ -x "$PY" ] || PY=python3
$PY -m pip install -q -r requirements.txt || { PY=python3; $PY -m pip install -q --user --break-system-packages -r requirements.txt; }
$PY manage.py makemigrations djangoapp && $PY manage.py migrate
export DJANGO_SUPERUSER_PASSWORD=Root12pass
$PY manage.py createsuperuser --noinput --username root --email root@example.com
pkill -f "manage.py runserver"; sleep 1
PYTHONUNBUFFERED=1 nohup $PY manage.py runserver 0.0.0.0:8000 > "$ROOT/../django_server" 2>&1 &
sleep 10

U=http://localhost:8000/djangoapp; A=http://localhost:3030
q() { printf '\n===== Task %s =====\n$ %s\n' "$1" "$2"; eval "$2"; echo; }
{
printf '\n===== Task 2 =====\n$ python3 manage.py runserver\n'; cat "$ROOT/../django_server"
q 5 "curl -s -c /tmp/ck -X POST $U/login -H 'Content-Type: application/json' -d '{\"userName\":\"root\",\"password\":\"Root12pass\"}'"
q 6 "curl -s -b /tmp/ck $U/logout"
q 8 "curl -s $A/fetchReviews/dealer/15"
q 9 "curl -s $A/fetchDealers"
q 10 "curl -s $A/fetchDealer/3"
q 11 "curl -s $A/fetchDealers/Kansas"
q 14-15 "curl -s $U/get_cars"
q 16 "curl -s http://localhost:5050/analyze/Fantastic%20services"
} > "$ROOT/../answers.txt"
echo; echo "DONE. Open answers.txt to see the answers."
