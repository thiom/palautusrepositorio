import pytest

from tuomari import EKA, TASAPELI, TOKA, Tuomari, saanto


def pelaa(tuomari, ekan_voitot, tokan_voitot):
    for _ in range(ekan_voitot):
        tuomari.kirjaa_siirto("k", "s")
    for _ in range(tokan_voitot):
        tuomari.kirjaa_siirto("s", "k")


@pytest.mark.parametrize(
    "eka, toka, tulos",
    [
        ("k", "k", TASAPELI), ("p", "p", TASAPELI), ("s", "s", TASAPELI),
        ("k", "s", EKA), ("s", "p", EKA), ("p", "k", EKA),
        ("s", "k", TOKA), ("p", "s", TOKA), ("k", "p", TOKA),
    ],
)
def test_kirjaa_siirto_palauttaa_tuloksen_ja_kasvattaa_pisteita(eka, toka, tulos):
    tuomari = Tuomari()

    assert tuomari.kirjaa_siirto(eka, toka) == tulos
    assert (tuomari.ekan_pisteet, tuomari.tokan_pisteet, tuomari.tasapelit) == (
        int(tulos == EKA), int(tulos == TOKA), int(tulos == TASAPELI)
    )


@pytest.mark.parametrize(
    "ekan_voitot, tokan_voitot, voittaja",
    [
        (0, 0, None),
        (2, 0, None),
        (3, 0, EKA),
        (3, 2, None),
        (4, 2, EKA),
        (4, 4, None),
        (4, 6, TOKA),
    ],
)
def test_voittaja_vaatii_kolme_voittoa_ja_kahden_johdon(ekan_voitot, tokan_voitot, voittaja):
    tuomari = Tuomari()
    pelaa(tuomari, ekan_voitot, tokan_voitot)

    assert tuomari.voittaja() == voittaja
    assert tuomari.peli_paattynyt() == (voittaja is not None)


def test_saanto_kertoo_voittorajan():
    assert saanto() == "voittaja tarvitsee vähintään 3 voittoa ja 2 voiton johdon"
