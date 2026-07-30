# Welcome to PokeDB

## Introduction

As an avid collector of Pokemon and a huge fan of large datasets (you can call me a nerd, it's alright), I have spent the last year formulating a google sheets document to hold all the cards I have collected.

But google sheets was missing a lot.

This project aimed to give my data a new form. A much, much better form. Unfortunately, I had to start small. I decided I wanted to start out by creating a database that held breif data about different pokemon and their cards.

## Documentation

All documentation (ER Diagrams, Requirements, and Schema) are stored at [/documentation](./documentation). Please download them to view.

## SQL Code

SQL for creating tables, filling them with data, and buisness-logic queries are visible in [/sql](./sql).

The [queries](./sql/queries.sql) file has no impact on the program and exists for documentation purposes only. The [create](./sql/seed_db/create.sql) and [insert](./sql/seed_db/insert/) files are accessed and ran by [seed.py](./python/seed.py).

## How to run locally

Because hosting a database is expensive, I am making you (lucky you!) run the database on your own device. But, as a trade for a sample of your computer's storage, I will do the entire building process for you! Aren't I so kind?

It's a very simple process for you. All you need to do is download this repository doing

```
git clone git@github.com:ihages/PokeDB.git

cd PokeDB

sudo ./run.sh
```

doing the `./run.sh` with sudo will allow all the postgresql and python dependencies to be installed.

## Demonstation

[**Database final application – Watch Video**](https://www.loom.com/share/52df9ac8e23b46fa842b163eae9e7fee)

[![Database final application](https://cdn.loom.com/sessions/thumbnails/52df9ac8e23b46fa842b163eae9e7fee-1ad8b1c966b89007-full-play.gif#t=0.1)](https://www.loom.com/share/52df9ac8e23b46fa842b163eae9e7fee)

## Data Disclosure

Artificial Intelligence was used in this project for gathering some of the data used in the insert statements. For this reason, data may not be wholey accurate. Additionally, due to 30 years worth of constant data additions, the databases in this application are summaries of what the whole dataset would include. Dummy data was used for the list of printed cards in `seed_db/insert/printed.sql`.

This dataset is not affilliated with the Pokemon Company or Nintendo. This project was created for the purpose of learning sql and is not intended for use outside of the programmer and their course instructors.

Completing the program's run via following screen instructions will delete the postgres database instant used. To ensure test data is not stored in your device, run

`sudo -u postgres dropdb pokedb`
