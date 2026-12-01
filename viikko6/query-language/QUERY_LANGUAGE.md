# Kyselykieli

Pelaajia voi hakea Python-koodin sijaan myös merkkijonona annettavalla kyselyllä:

```python
from query_parser import parse

matcher = parse("team = NYR and goals >= 10 and goals < 20")

for player in stats.matches(matcher):
    print(player)
```

## Syntaksi

### Ehdot

| Ehto | Merkitys | Esimerkki |
|---|---|---|
| `team = XXX` | pelaaja pelaa joukkueessa XXX | `team = NYR` |
| `<attribuutti> >= <luku>` | attribuutin arvo on vähintään luku | `goals >= 10` |
| `<attribuutti> < <luku>` | attribuutin arvo on pienempi kuin luku | `assists < 5` |

Sallitut attribuutit ovat `goals`, `assists` ja `points` (maalit + syötöt).
Luvut ovat ei-negatiivisia kokonaislukuja.

### Ehtojen yhdistäminen

Ehtoja yhdistetään sanoilla `and` ja `or`. **`and` sitoo vahvemmin kuin `or`**, joten

```
team = PHI and assists >= 10 or team = EDM
```

tarkoittaa `(team = PHI and assists >= 10) or (team = EDM)`. Sulkeita kieli ei tue.

Välilyönnit operaattorien ympärillä ovat vapaaehtoisia: `goals>=10` toimii yhtä hyvin kuin `goals >= 10`.

### Kielioppi

```
query     := and_query ( "or" and_query )*
and_query := condition ( "and" condition )*
condition := "team" "=" TEAM
           | ATTR ">=" INT
           | ATTR "<" INT
ATTR      := "goals" | "assists" | "points"
```

### Virheet

Virheellinen kysely nostaa `ValueError`-poikkeuksen, jonka viesti kertoo vian:

| Kysely | Virheilmoitus |
|---|---|
| `shots >= 5` | Tuntematon attribuutti: 'shots' |
| `goals >= x` | Odotettiin lukua, saatiin 'x' |
| `team NYR` | Odotettiin '=', saatiin 'NYR' |
| `team = NYR and` | Kysely päättyi kesken |
| `goals >= 5 goals` | Odottamaton token: 'goals' |
| `goals > 5` | Tuntematon merkki kohdassa 5: ' > 5' |

## Esimerkkejä

NYR:n pelaajat, joilla on 10–19 maalia:

```python
parse("team = NYR and goals >= 10 and goals < 20")
```

```
Alexis Lafrenière    NYR          17 + 28 = 45
Jonny Brodzinski     NYR          12 + 7  = 19
Adam Fox             NYR          10 + 51 = 61
```

PHI:n pelaajat, joilla on vähintään 10 syöttöä ja alle 10 maalia, sekä EDM:n pelaajat, joilla on vähintään 50 pistettä:

```python
parse("team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50")
```

```
Egor Zamula          PHI          3  + 12 = 15
Connor McDavid       EDM          26 + 74 = 100
Evan Bouchard        EDM          14 + 53 = 67
Rasmus Ristolainen   PHI          4  + 15 = 19
Nick Seeler          PHI          3  + 17 = 20
Leon Draisaitl       EDM          52 + 54 = 106
Cam York             PHI          4  + 13 = 17
Jamie Drysdale       PHI          7  + 13 = 20
Travis Sanheim       PHI          8  + 22 = 30
```

Muita esimerkkejä:

```python
parse("goals >= 50")                          # vähintään 50 maalia
parse("team = COL or team = FLA or team = BOS")  # jonkin kolmesta joukkueesta pelaajat
parse("points >= 70 and assists < 40")        # paljon pisteitä, mutta pääosin maaleista
```

## Toteutus

Toteutus koostuu kolmesta kerroksesta:

1. **Matcherit** (`src/matchers.py`): pieniä olioita, joilla on metodi `test(player)`. Ne muodostavat *Composite*-rakenteen: `And`, `Or` ja `Not` sisältävät muita matchereita.
2. **Kyselyrakentaja** (`src/query_builder.py`): `QueryBuilder` kokoaa matcher-puun metodiketjulla. Jokainen metodi palauttaa *uuden* rakentajan, joten samaa rakentajaa voi käyttää monen kyselyn pohjana.
3. **Jäsennin** (`src/query_parser.py`): `parse` muuttaa merkkijonon tokeneiksi ja jäsentää ne kieliopin mukaisesti. Matcheria se ei kokoa itse vaan käyttää `QueryBuilder`ia.

### Kyselyn kulku

```mermaid
flowchart LR
    A["merkkijono<br/>'team = NYR and goals >= 10'"] --> B["tokenize()"]
    B --> C["tokenit<br/>['team', '=', 'NYR', 'and', 'goals', '>=', '10']"]
    C --> D["_Parser"]
    D -- "plays_in, has_at_least,<br/>has_fewer_than, one_of" --> E["QueryBuilder"]
    E -- "build()" --> F["matcher-puu"]
    F --> G["Statistics.matches()"]
    G --> H["pelaajalista"]
```

### Jäsennin

Jäsennin on *rekursiivisesti etenevä* (recursive descent): jokaista kieliopin sääntöä vastaa yksi metodi. Presedenssi syntyy siitä, että `or`-taso kutsuu `and`-tasoa, joka puolestaan kutsuu yksittäisen ehdon jäsentäjää.

```mermaid
flowchart TD
    P["parse()"] --> Q["query: and_query ('or' and_query)*"]
    Q --> AQ["_and_query: condition ('and' condition)*"]
    AQ --> C["_condition"]
    C -- "team = X" --> PI["builder.plays_in(X)"]
    C -- "attr >= n" --> HA["builder.has_at_least(n, attr)"]
    C -- "attr < n" --> HF["builder.has_fewer_than(n, attr)"]
    Q -- "yksi and_query" --> B1["builder.build()"]
    Q -- "useita and_queryja" --> B2["QueryBuilder().one_of(*builders).build()"]
```

Jokainen `and`-ketju jäsennetään omaksi `QueryBuilder`-ketjukseen. Jos `or`-osia on useita, ne yhdistetään metodilla `one_of`.

### Luokkarakenne

```mermaid
classDiagram
    class Matcher {
        <<interface>>
        test(player) bool
    }
    class All
    class And {
        matchers
    }
    class Or {
        matchers
    }
    class Not {
        matcher
    }
    class PlaysIn {
        team
    }
    class HasAtLeast {
        value
        attr
    }
    class HasFewerThan {
        value
        attr
    }
    class QueryBuilder {
        matcher
        plays_in(team) QueryBuilder
        has_at_least(value, attr) QueryBuilder
        has_fewer_than(value, attr) QueryBuilder
        one_of(*builders) QueryBuilder
        build() Matcher
    }
    class query_parser {
        <<module>>
        parse(text) Matcher
        tokenize(text) list
    }

    Matcher <|.. All
    Matcher <|.. And
    Matcher <|.. Or
    Matcher <|.. Not
    Matcher <|.. PlaysIn
    Matcher <|.. HasAtLeast
    Matcher <|.. HasFewerThan
    And o-- Matcher
    Or o-- Matcher
    Not o-- Matcher
    QueryBuilder --> Matcher : kokoaa
    query_parser --> QueryBuilder : käyttää
```

`Matcher` ei ole koodissa oma luokka. Pythonissa riittää, että oliolla on `test`-metodi (duck typing). Kaaviossa se näkyy rajapintana selkeyden vuoksi.

### Esimerkkikyselyn matcher-puu

Kysely `team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50` tuottaa seuraavan puun. `and` sitoo vahvemmin, joten `Or` on puun juuressa.

```mermaid
graph TD
    OR["Or"] --> A1["And"]
    OR --> A2["And"]
    A1 --> P1["PlaysIn('PHI')"]
    A1 --> H1["HasAtLeast(10, 'assists')"]
    A1 --> F1["HasFewerThan(10, 'goals')"]
    A2 --> P2["PlaysIn('EDM')"]
    A2 --> H2["HasAtLeast(50, 'points')"]
```

Kaavio on yksinkertaistettu. `QueryBuilder` lisää ehdot yksi kerrallaan muodossa `And(edellinen, uusi)` ja aloittaa `All()`-matcherista, joten todellinen puu on sisäkkäisempi, esim. `And(And(And(All(), PlaysIn('PHI')), HasAtLeast(...)), HasFewerThan(...))`. Lopputulos on loogisesti sama.
