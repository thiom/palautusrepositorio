* Miten Playwright MCP -palvelimen käyttö sujui, ja löysikö agentti selaimella ongelmia?
    * Sujui ilman ongelmia
* Ottiko agentti skillsin käyttöön ilman erillistä pyyntöä? Miten kuvauksen sanamuoto vaikutti siihen?
    * Otti käyttöön ilman pyyntöa.
* Milloin käyttäisit skillsiä, milloin prompt-tiedostoa ja milloin ohjetiedostoa?
    * Skill sopii tarkasti määritellylle tehtävälle, joka on luonteeltaan toistuva.
    Agentti voi kutsua näitä tarpeen vaatiessa, joten toimii tehtäviin joita käyttäjä
    haluaa agentin pystyvän toteuttaa itsenäisesti.
    * Prompt-tiedostoa agentti ei voi kutsua itse, joten se toimii tilanteisiin,
    joissa käyttäjä haluaa toteuttaa jonkin sen siltävän asian vain itsensä määrämällä
    hetkellä.
    * Ladataan jokaisen keskustelun alkuun, joten sopii sellaisille säännöille,
    jotka koskevat melkolailla kaikkia agentille annettavia tehtäviä. Kuluttaa
    siis jokaisen keskustelun kontekstia, joten siihen kannattaa kirjata asioita
    aika harkiten.
