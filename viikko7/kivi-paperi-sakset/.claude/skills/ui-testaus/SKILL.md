---
name: ui-testaus
description: 'Testaa sovelluksen web-käyttöliittymän selaimella. Käytä kun
 käyttöliittymää on muutettu tai kun pyydetään testaamaan käyttöliittymä.'
---
Testaa kivi-paperi-sakset-sovelluksen web-käyttöliittymä selaimella ja raportoi tulokset.
Älä muuta sovelluksen koodia testauksen aikana: jos löydät virheen, raportoi se.

## 1. Sovelluksen käynnistys

1. Käynnistä sovellus projektin juuresta taustalle komennolla `bash run.sh`.
   Skripti asentaa riippuvuudet (`uv sync`) ja käynnistää Flask-sovelluksen, eikä se
   palaa ennen kuin sovellus pysäytetään, joten aja se taustaprosessina.
2. Sovellus toimii osoitteessa **http://localhost:5001**. Porttia 5000 ei saa käyttää,
   koska se on Macissa varattu.
3. Jos portti 5001 on jo käytössä, tarkista ensin, onko siinä jo tämä sovellus
   (etusivun otsikko on "valitse vastustaja"). Jos ei ole, käynnistä sovellus toiseen
   porttiin: `PORT=5003 bash run.sh`, ja käytä sitä porttia kaikissa testeissä.
4. Odota, että `curl -s -o /dev/null -w '%{http_code}' http://localhost:5001/` palauttaa 200.
5. Testauksen lopuksi pysäytä itse käynnistämäsi sovellus ja sulje selain.

## 2. Testausväline: Playwright MCP

- Testaa selaimella **Playwright MCP:n** työkaluilla (`browser_navigate`,
  `browser_snapshot`, `browser_click`, `browser_evaluate`, `browser_take_screenshot`,
  `browser_close`). Älä korvaa selaintestausta curlilla tai Robot Framework -testien
  ajamisella.
- Jos Playwright MCP ei ole käytettävissä, keskeytä ja kerro käyttäjälle, että se
  lisätään komennolla `claude mcp add playwright -- npx @playwright/mcp@latest`.
- Lue sivun tila `browser_snapshot`-työkalulla ja vertaa näkyviä tekstejä tarkasti
  odotettuihin. Ota kuvakaappaus jokaisesta epäonnistuneesta tilanteesta.
- Aloita jokainen tilanne etusivulta valitsemalla vastustaja, jolloin peli alkaa
  puhtaalta pöydältä.

Sivun rakenne: otsikko `h1`, sääntö `.goal`, siirtonapit `.choices` (kivi, paperi,
sakset), pistetilanne `.score` muodossa `1 – 0 · tasapelit 0`, edellinen kierros
`.muted` muodossa `pelaaja 1: kivi · pelaaja 2: sakset · pelaaja 1 voitti`, voittaja
`.winner` ja "lopeta"-painike yläpalkissa.

## 3. Testattavat tilanteet

### Etusivu
1. Etusivulla on otsikko "valitse vastustaja", kolme vaihtoehtoa (ihminen, tekoäly,
   parannettu tekoäly) ja sääntö "voittaja tarvitsee vähintään 3 voittoa ja 2 voiton johdon".
2. Osoite `/peli` ilman käynnissä olevaa peliä ohjaa etusivulle.

### Kaksinpeli (ihminen)
3. Otsikko on ensin "pelaaja 1". Kun pelaaja 1 on valinnut, otsikko on "pelaaja 2",
   eikä pelaaja 1:n valinta näy sivulla.
4. Pelaaja 1 voittaa (kivi–sakset), pelaaja 2 voittaa (kivi–paperi) ja tasapeli
   (sakset–sakset). Tarkista pistetilanne ja edellisen kierroksen kuvaus.

### Pelin päättyminen (vähintään 3 voittoa ja 2 voiton johto)
5. Tilanteessa 2–0 peli jatkuu.
6. Tasapelit eivät päätä peliä: 6 tasapeliä → 0–0, tasapelit 6, peli jatkuu.
7. Tilanteessa 3–0 peli päättyy: otsikko "kiitos!", voittaja "pelaaja 1 voitti pelin",
   siirtonapit eivät enää näy.
8. Tilanteessa 3–2 peli jatkuu (vain yhden voiton johto), ja 4–2 päättää pelin.
9. Tilanteessa 4–4 peli jatkuu, ja tilanteessa 4–6 se päättyy: "pelaaja 2 voitti pelin".
10. Kun päättyneen pelin sivu (`/peli`) ladataan uudelleen, peli pysyy päättyneenä.
    "uusi peli" -linkistä pääsee aloittamaan uuden pelin tilanteesta 0–0.

### Tekoäly
11. Otsikko on "sinun siirtosi". Tekoäly pelaa vuorotellen paperi, sakset, kivi:
    kolme kertaa kivi → tietokone voitti, voitit, tasapeli → 1–1, tasapelit 1.
12. Valinnoilla sakset, kivi, paperi pelaaja voittaa 3–0: "voitit pelin".
13. Valinnoilla kivi, paperi, sakset tietokone voittaa 0–3: "tietokone voitti pelin".

### Parannettu tekoäly
14. Parannettu tekoäly pelaa kaksi ensimmäistä kierrosta kivellä.
15. Kun pelaaja valitsee kolme kertaa kiven, tietokone pelaa kolmannella kierroksella
    paperin ("tietokone voitti").

### Virheellinen syöte
Virheellisiä arvoja ei voi valita käyttöliittymästä, joten lähetä ne selaimessa
`browser_evaluate`-työkalulla, jolloin pyyntö kulkee saman session evästeellä, ja lataa
sivu sen jälkeen uudelleen. Esimerkki:
`fetch('/siirto', {method: 'POST', body: new URLSearchParams({siirto: 'x'})})`.

16. Peli tekoälyä vastaan: virheellinen siirto (`x`, tyhjä arvo, `kivi`) ei muuta
    pistetilannetta eikä edellisen kierroksen kuvausta, ja peli jatkuu.
17. Parannettu tekoäly: kun virheellinen siirto lähetetään ennen ensimmäistä kierrosta,
    tekoäly pelaa silti kaksi ensimmäistä kierrosta kivellä (virheellinen siirto ei
    päädy tekoälyn muistiin).
18. Kaksinpeli: virheellinen ensimmäinen siirto pitää vuoron pelaaja 1:llä. Virheellinen
    toinen siirto ei muuta pisteitä.
19. `POST /uusi` tuntemattomalla tyypillä (esim. `tyyppi=z`) ohjaa etusivulle eikä
    käynnistä peliä.

### Lopettaminen
20. Kesken pelin "lopeta" näyttää otsikon "kiitos!" ja pistetilanteen ilman voittajaa.
21. Lopetuksen jälkeen `/peli` ohjaa etusivulle, eikä lopetettua peliä voi jatkaa.

## 4. Raportointi

Raportoi tulokset käyttäjälle tässä muodossa:

1. **Yhteenveto**: testattu osoite, sovelluksen versio (`git log -1 --oneline`) ja
   tulos, esim. "21 tilannetta, 20 OK, 1 VIRHE".
2. **Taulukko kaikista testatuista tilanteista** numerojärjestyksessä:

   | # | Tilanne | Odotettu | Havaittu | Tulos |
   |---|---------|----------|----------|-------|
   | 7 | 3–0 päättää pelin | "pelaaja 1 voitti pelin" | "pelaaja 1 voitti pelin" | OK |

   Tulos on **OK**, **VIRHE** tai **EI TESTATTU** (kerro syy).
3. **Virheet**: jokaisesta virheestä toistamisen vaiheet, odotettu ja havaittu tulos,
   kuvakaappauksen polku sekä arvio, mikä tiedosto todennäköisesti aiheuttaa virheen.
4. **Muut havainnot**: esim. ulkoasuongelmat, konsolin virheilmoitukset tai
   hämmentävät tekstit. Nämä eivät ole testien epäonnistumisia.
