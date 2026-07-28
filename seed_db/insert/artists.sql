INSERT INTO artist (name, type, country, website, wikiLink)
VALUES
    (
        'Mitsuhiro Arita',
        'individual',
        NULL,
        NULL,
        'https://bulbapedia.bulbagarden.net/wiki/Mitsuhiro_Arita'
    ),
    (
        'Ken Sugimori',
        'individual',
        NULL,
        NULL,
        'https://bulbapedia.bulbagarden.net/wiki/Ken_Sugimori'
    ),
    (
        'Keiji Kinebuchi',
        'individual',
        NULL,
        NULL,
        'https://bulbapedia.bulbagarden.net/wiki/Keiji_Kinebuchi'
    ),
    (
        'Tomoaki Imakuni',
        'individual',
        NULL,
        NULL,
        'https://bulbapedia.bulbagarden.net/wiki/Tomoaki_Imakuni'
    )
ON CONFLICT (name) DO NOTHING;