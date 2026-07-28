-- count number of cards per set
select
    s.englishName,
    s.language,
    count(*) as 'cards'
from
    printed p
    join set_released s on s.set_id = p.set_id
group by
    s.set_id;

-- count number of cards per pokemon
select
    d.englishName,
    count(*) as 'count'
from
    printed p
    join pokedex d on p.dexNo = d.dexNo
group by
    d.englishName;

-- count number of cards per artist
select
    a.name,
    count(*) as 'count'
from
    artist a
    join printed p on p.artist = a.name
group by
    a.name;

-- return pokemon evolutions by stage
select
    p0.englishName as 'basic',
    p1.englishName as 'stage1',
    p2.englishName as 'stage2'
from
    evolutions b -- basic
    left join pokedex p0 on b.evolvesFrom = p0.id -- stage 1
    left join pokedex p1 on b.evolvesTo = p1.id -- name stage 1
    left join evolutions s1 on b.evolvesTo = s1.evolvesFrom -- stage 2
    left join pokedex p2 on s1.evolvesTo = p2.id -- name stage 2
where
    not exists (
        select
            1
        from
            evolutions s2
        where
            s2.evolvesTo = b.evolvesFrom
    );

-- return all cards for a specific pokemon (ex. pikachu)
select
    p.englishName,
    CONCAT (p.cardNumber, "/", s.numberOfCards) as "cardNumber",
    CONCAT (s.language, " ", s.englishName) as 'set',
    p.priceChartLink,
    rarity,
    holographics,
    artist
from
    printed p
    join pokedex d on p.dexNo = d.dexno
    join set_released s on s.set_id = p.set_id
where
    d.englishName = "Pikachu"