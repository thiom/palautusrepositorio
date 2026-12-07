*** Settings ***
Resource  resource.robot
Suite Setup     Open And Configure Browser
Suite Teardown  Close Browser
Test Setup      Open Front Page In New Session

*** Test Cases ***
Player chooses against the computer
    Start Game Against  tekoäly
    Heading Should Be  sinun siirtosi

Computer chooses paper, scissors and rock in turn
    Start Game Against  tekoäly
    Choose  kivi
    Previous Round Should Be  sinä: kivi · tietokone: paperi · tietokone voitti
    Choose  kivi
    Previous Round Should Be  sinä: kivi · tietokone: sakset · voitit
    Choose  kivi
    Previous Round Should Be  sinä: kivi · tietokone: kivi · tasapeli
    Score Should Be  1 – 1 · tasapelit 1

Improved computer starts with rock
    Start Game Against  parannettu tekoäly
    Heading Should Be  sinun siirtosi
    Choose  paperi
    Previous Round Should Be  sinä: paperi · tietokone: kivi · voitit
    Choose  sakset
    Previous Round Should Be  sinä: sakset · tietokone: kivi · tietokone voitti
    Score Should Be  1 – 1 · tasapelit 0

Improved computer learns from the moves of the player
    Start Game Against  parannettu tekoäly
    # after kivi the player has always played kivi, so the computer plays paperi
    Choose  kivi
    Choose  kivi
    Choose  kivi
    Previous Round Should Be  sinä: kivi · tietokone: paperi · tietokone voitti
