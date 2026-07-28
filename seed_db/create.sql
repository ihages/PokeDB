DROP TABLE IF EXISTS printed CASCADE;
DROP TABLE IF EXISTS evolutions CASCADE;
DROP TABLE IF EXISTS pokedex CASCADE;
DROP TABLE IF EXISTS artist CASCADE;
DROP TABLE IF EXISTS setReleased CASCADE;

CREATE TABLE IF NOT EXISTS artist (
    name VARCHAR(50) PRIMARY KEY,
    type VARCHAR(50) NOT NULL,
    country VARCHAR(50),
    website VARCHAR(250),
    wikiLink VARCHAR(250)
);

CREATE TABLE IF NOT EXISTS pokedex (
    id SERIAL PRIMARY KEY,
    dexno INTEGER NOT NULL,
    englishname VARCHAR(50) NOT NULL,
    generation INTEGER NOT NULL,
    region VARCHAR(50),
    form VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS evolutions (
    id SERIAL PRIMARY KEY,
    evolvesFrom INTEGER NOT NULL,
    evolvesTo INTEGER NOT NULL,
    FOREIGN KEY (evolvesFrom) REFERENCES pokedex(id),
    FOREIGN KEY (evolvesTo) REFERENCES pokedex(id)
);

CREATE TABLE IF NOT EXISTS set_released (
    set_id INTEGER PRIMARY KEY,
    englishName VARCHAR(100) NOT NULL,
    datePublished DATE NOT NULL,
    setNumber INTEGER NOT NULL,
    language VARCHAR(50) NOT NULL,
    numberOfCards INTEGER
);

CREATE TABLE IF NOT EXISTS printed (
    id SERIAL PRIMARY KEY,
    dexNo INTEGER NOT NULL,
    englishName VARCHAR(100) NOT NULL,
    cardNumber INTEGER NOT NULL,
    set_id INTEGER NOT NULL,
    rarity VARCHAR(50) NOT NULL,
    holographics VARCHAR(50),
    priceChartLink VARCHAR(255),
    artist VARCHAR(50) NOT NULL,
    FOREIGN KEY (dexNo) REFERENCES pokedex(id),
    FOREIGN KEY (set_id) REFERENCES set_released(set_id)
);
