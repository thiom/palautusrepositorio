*** Settings ***
Resource  resource.robot
Suite Setup     Open And Configure Browser
Suite Teardown  Close Browser
Test Setup      Open Front Page In New Session

*** Test Cases ***
Front page tells when the game ends
    Get Text  .muted  ==  peli päättyy, kun jompikumpi saa 5 voittoa

Game continues after four wins
    Start Game Against  ihminen
    Play Two Player Rounds  4  kivi  sakset
    Heading Should Be  pelaaja 1
    Score Should Be  4 – 0 · tasapelit 0

Ties do not end the game
    Start Game Against  ihminen
    Play Two Player Rounds  6  kivi  kivi
    Heading Should Be  pelaaja 1
    Score Should Be  0 – 0 · tasapelit 6

Game ends when the first player gets five wins
    Start Game Against  ihminen
    Play Two Player Rounds  5  kivi  sakset
    Game Should Be Over  pelaaja 1 voitti pelin  5 – 0 · tasapelit 0
    Previous Round Should Be  pelaaja 1: kivi · pelaaja 2: sakset · pelaaja 1 voitti

Game ends when the second player gets five wins
    Start Game Against  ihminen
    Play Two Player Rounds  2  kivi  sakset
    Play Two Player Rounds  5  sakset  kivi
    Game Should Be Over  pelaaja 2 voitti pelin  2 – 5 · tasapelit 0

Game ends when the player beats the computer five times
    Start Game Against  tekoäly
    # the computer plays paperi, sakset and kivi in turn
    FOR  ${siirto}  IN  sakset  kivi  paperi  sakset  kivi
        Choose  ${siirto}
    END
    Game Should Be Over  voitit pelin  5 – 0 · tasapelit 0

Game ends when the computer wins five times
    Start Game Against  tekoäly
    FOR  ${siirto}  IN  kivi  paperi  sakset  kivi  paperi
        Choose  ${siirto}
    END
    Game Should Be Over  tietokone voitti pelin  0 – 5 · tasapelit 0

Ended game stays over
    Start Game Against  ihminen
    Play Two Player Rounds  5  kivi  sakset
    Go To  ${HOME_URL}/peli
    Game Should Be Over  pelaaja 1 voitti pelin  5 – 0 · tasapelit 0

New game can be started after the game has ended
    Start Game Against  ihminen
    Play Two Player Rounds  5  kivi  sakset
    Click  text="uusi peli"
    Choose  ihminen
    Score Should Be  0 – 0 · tasapelit 0

Quitting before five wins shows no winner
    Start Game Against  ihminen
    Play Two Player Rounds  1  kivi  sakset
    Quit Game
    Heading Should Be  kiitos!
    Get Element Count  .winner  ==  0
