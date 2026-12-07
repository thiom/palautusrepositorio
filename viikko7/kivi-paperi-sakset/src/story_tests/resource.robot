*** Settings ***
Library  Browser

*** Variables ***
${SERVER}     localhost:5001
${DELAY}      300ms
${HOME_URL}   http://${SERVER}
${BROWSER}    chromium
${HEADLESS}   false

*** Keywords ***
Open And Configure Browser
    IF  $HEADLESS == 'true'
        New Browser  browser=${BROWSER}  headless=True
    ELSE
        New Browser  browser=${BROWSER}  headless=False  slowMo=${DELAY}
    END

# jokainen testi alkaa uudella sessiolla etusivulta
Open Front Page In New Session
    New Context
    New Page  ${HOME_URL}

Front Page Should Be Open
    Get Url  ==  ${HOME_URL}/
    Get Text  h1  ==  valitse vastustaja

Choose
    [Arguments]  ${nimi}
    Click  .choices button >> text="${nimi}"

Start Game Against
    [Arguments]  ${vastustaja}
    Go To  ${HOME_URL}
    Choose  ${vastustaja}

Start Game To Wins
    [Arguments]  ${vastustaja}  ${voittoja}
    Go To  ${HOME_URL}
    Click  .goal-choice label >> text="${voittoja}"
    Choose  ${vastustaja}

Heading Should Be
    [Arguments]  ${teksti}
    Get Text  h1  ==  ${teksti}

Score Should Be
    [Arguments]  ${teksti}
    Get Text  .score  ==  ${teksti}

Previous Round Should Be
    [Arguments]  ${teksti}
    Get Text  .muted  ==  ${teksti}

Quit Game
    Click  text="lopeta"

Game Should Be Over
    [Arguments]  ${voittaja}  ${tilanne}
    Heading Should Be  kiitos!
    Get Text  .winner  ==  ${voittaja}
    Score Should Be  ${tilanne}
    Get Element Count  .choices  ==  0

Play Two Player Rounds
    [Arguments]  ${kierroksia}  ${ekan_siirto}  ${tokan_siirto}
    FOR  ${_}  IN RANGE  ${kierroksia}
        Choose  ${ekan_siirto}
        Choose  ${tokan_siirto}
    END
