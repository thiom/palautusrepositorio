*** Settings ***
Resource  resource.robot
Suite Setup     Open And Configure Browser
Suite Teardown  Close Browser
Test Setup      Open Front Page In New Session

*** Test Cases ***
Front page offers three opponents
    Front Page Should Be Open
    Get Element Count  .choices button  ==  3
    Get Text  .choices  *=  ihminen
    Get Text  .choices  *=  tekoäly
    Get Text  .choices  *=  parannettu tekoäly

Game page without a game leads to the front page
    Go To  ${HOME_URL}/peli
    Front Page Should Be Open

Game starts with no points
    Start Game Against  tekoäly
    Get Url  ==  ${HOME_URL}/peli
    Score Should Be  0 – 0 · tasapelit 0
    Get Element Count  .muted  ==  0

Game page offers rock, paper and scissors
    Start Game Against  tekoäly
    Get Element Count  .choices button  ==  3
    Get Text  .choices  *=  kivi
    Get Text  .choices  *=  paperi
    Get Text  .choices  *=  sakset

Quitting shows the final score
    Start Game Against  tekoäly
    # the computer starts with paperi
    Choose  kivi
    Quit Game
    Heading Should Be  kiitos!
    Score Should Be  0 – 1 · tasapelit 0

New game can be started after quitting
    Start Game Against  tekoäly
    Choose  kivi
    Quit Game
    Click  text="uusi peli"
    Front Page Should Be Open
    Choose  tekoäly
    Score Should Be  0 – 0 · tasapelit 0

Quit game cannot be continued
    Start Game Against  tekoäly
    Quit Game
    Go To  ${HOME_URL}/peli
    Front Page Should Be Open
