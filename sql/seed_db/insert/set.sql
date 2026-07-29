INSERT INTO set_released (
    set_id,
    englishName,
    datePublished,
    setNumber,
    language,
    numberOfCards
)
VALUES
    (1, 'Base Set', '1999-01-09', 1, 'English', 102),
    (2, 'Jungle', '1999-06-16', 2, 'English', 64),
    (3, 'Fossil', '1999-10-10', 3, 'English', 62),
    (4, 'Base Set 2', '2000-02-24', 4, 'English', 130),
    (5, 'Team Rocket', '2000-04-24', 5, 'English', 83),
    (6, 'Gym Heroes', '2000-08-14', 6, 'English', 132),
    (7, 'Gym Challenge', '2000-10-16', 7, 'English', 132),
    (8, 'Base Set', '1999-01-09', 1, 'Japanese', 102),
    (9, 'Jungle', '1999-06-16', 2, 'Japanese', 64),
    (10, 'Fossil', '1999-10-10', 3, 'Japanese', 62),
    (11, 'Base Set 2', '2000-02-24', 4, 'Japanese', 130),
    (12, 'Team Rocket', '2000-04-24', 5, 'Japanese', 83),
    (13, 'Gym Heroes', '2000-08-14', 6, 'Japanese', 132),
    (14, 'Gym Challenge', '2000-10-16', 7, 'Japanese', 132)
    ON CONFLICT (set_id) DO NOTHING;
