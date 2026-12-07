*** Settings ***
Resource  resource.robot
Suite Setup     Open And Configure Browser
Suite Teardown  Close Browser
Test Setup      Open Front Page In New Session

*** Variables ***
${SAANTO}  voittaja tarvitsee vähintään 3 voittoa ja 2 voiton johdon

*** Test Cases ***
Front page tells the rule
    Get Text  .goal  ==  ${SAANTO}

Game page tells the rule
    Start Game Against  ihminen
    Get Text  .goal  ==  ${SAANTO}

Game continues after two wins
    Start Game Against  ihminen
    First Player Wins Rounds  2
    Heading Should Be  pelaaja 1
    Score Should Be  2 – 0 · tasapelit 0

Ties do not end the game
    Start Game Against  ihminen
    Play Two Player Rounds  6  kivi  kivi
    Heading Should Be  pelaaja 1
    Score Should Be  0 – 0 · tasapelit 6

Game ends at three wins with a lead of two
    Start Game Against  ihminen
    First Player Wins Rounds  3
    Game Should Be Over  pelaaja 1 voitti pelin  3 – 0 · tasapelit 0
    Previous Round Should Be  pelaaja 1: kivi · pelaaja 2: sakset · pelaaja 1 voitti

Game continues at three wins with a lead of one
    Start Game Against  ihminen
    Second Player Wins Rounds  2
    First Player Wins Rounds  3
    Heading Should Be  pelaaja 1
    Score Should Be  3 – 2 · tasapelit 0
    First Player Wins Rounds  1
    Game Should Be Over  pelaaja 1 voitti pelin  4 – 2 · tasapelit 0

Game continues until one player is two wins ahead
    Start Game Against  ihminen
    FOR  ${_}  IN RANGE  4
        First Player Wins Rounds  1
        Second Player Wins Rounds  1
    END
    Heading Should Be  pelaaja 1
    Score Should Be  4 – 4 · tasapelit 0
    Second Player Wins Rounds  2
    Game Should Be Over  pelaaja 2 voitti pelin  4 – 6 · tasapelit 0

Game ends when the player beats the computer
    Start Game Against  tekoäly
    # the computer plays paperi, sakset and kivi in turn
    FOR  ${siirto}  IN  sakset  kivi  paperi
        Choose  ${siirto}
    END
    Game Should Be Over  voitit pelin  3 – 0 · tasapelit 0

Game ends when the computer wins
    Start Game Against  tekoäly
    FOR  ${siirto}  IN  kivi  paperi  sakset
        Choose  ${siirto}
    END
    Game Should Be Over  tietokone voitti pelin  0 – 3 · tasapelit 0

Ended game stays over
    Start Game Against  ihminen
    First Player Wins Rounds  3
    Go To  ${HOME_URL}/peli
    Game Should Be Over  pelaaja 1 voitti pelin  3 – 0 · tasapelit 0

New game can be started after the game has ended
    Start Game Against  ihminen
    First Player Wins Rounds  3
    Click  text="uusi peli"
    Choose  ihminen
    Score Should Be  0 – 0 · tasapelit 0

Quitting before the game has ended shows no winner
    Start Game Against  ihminen
    First Player Wins Rounds  1
    Quit Game
    Heading Should Be  kiitos!
    Get Element Count  .winner  ==  0
