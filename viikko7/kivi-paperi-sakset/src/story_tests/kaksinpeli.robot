*** Settings ***
Resource  resource.robot
Suite Setup     Open And Configure Browser
Suite Teardown  Close Browser
Test Setup      Open Front Page In New Session

*** Test Cases ***
First player chooses first
    Start Game Against  ihminen
    Heading Should Be  pelaaja 1

Second player chooses after the first without seeing the choice
    Start Game Against  ihminen
    Choose  kivi
    Heading Should Be  pelaaja 2
    Score Should Be  0 – 0 · tasapelit 0
    Get Element Count  .muted  ==  0

First player wins
    Start Game Against  ihminen
    Choose  kivi
    Choose  sakset
    Score Should Be  1 – 0 · tasapelit 0
    Previous Round Should Be  pelaaja 1: kivi · pelaaja 2: sakset · pelaaja 1 voitti
    Heading Should Be  pelaaja 1

Second player wins
    Start Game Against  ihminen
    Choose  kivi
    Choose  paperi
    Score Should Be  0 – 1 · tasapelit 0
    Previous Round Should Be  pelaaja 1: kivi · pelaaja 2: paperi · pelaaja 2 voitti

Same choices are a tie
    Start Game Against  ihminen
    Choose  sakset
    Choose  sakset
    Score Should Be  0 – 0 · tasapelit 1
    Previous Round Should Be  pelaaja 1: sakset · pelaaja 2: sakset · tasapeli

Points add up over rounds
    Start Game Against  ihminen
    Choose  kivi
    Choose  sakset
    Choose  paperi
    Choose  paperi
    Choose  sakset
    Choose  kivi
    Score Should Be  1 – 1 · tasapelit 1
