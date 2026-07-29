#!/bin/bash

echo "Installing dependencies..."
sudo apt-get update > /dev/null 2>&1
sudo apt-get install -y python3 python3-pip > /dev/null 2>&1
sudo apt-get install -y postgresql postgresql-contrib > /dev/null 2>&1
sudo apt-get install -y libpq-dev gcc > /dev/null 2>&1

echo "Creating local database..."
sudo -u postgres psql -c "CREATE DATABASE pokedb;" > /dev/null 2>&1

echo "Setting postgres password..."
sudo -u postgres psql -c "ALTER USER postgres WITH PASSWORD 'password';" > /dev/null 2>&1

echo "Granting privileges..."
sudo -u postgres psql -c "GRANT ALL PRIVILEGES ON DATABASE pokedb TO postgres;"> /dev/null 2>&1

python3 -m venv python/venv
source python/venv/bin/activate

pip install -r requirements.txt > /dev/null 2>&1

echo "Seeding the database..."
python3 python/seed.py

echo "Starting local application..."
python python/app.py
sudo -u postgres dropdb pokedb
