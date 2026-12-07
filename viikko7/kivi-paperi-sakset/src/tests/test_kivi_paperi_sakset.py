from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly
from tuomari import EKA, TOKA


class MuistavaTekoaly:
    """Valetekoäly, joka muistaa kaikki sille kerrotut siirrot."""

    def __init__(self, siirto="k"):
        self.siirto = siirto
        self.nahdyt = []

    def anna_siirto(self):
        return self.siirto

    def aseta_siirto(self, siirto):
        self.nahdyt.append(siirto)


def test_kierros_tekoalya_vastaan_palauttaa_tekoalyn_siirron_ja_tuloksen():
    tekoaly = MuistavaTekoaly("s")
    peli = KPSTekoaly(tekoaly)

    assert peli.pelaa_kierros("k") == ("s", EKA)
    assert tekoaly.nahdyt == ["k"]


def test_virheellinen_siirto_ei_paady_tekoalyn_muistiin():
    tekoaly = MuistavaTekoaly()
    peli = KPSTekoaly(tekoaly)

    assert peli.pelaa_kierros("x") is None
    assert tekoaly.nahdyt == []
    assert peli.tuomari.tasapelit + peli.tuomari.ekan_pisteet + peli.tuomari.tokan_pisteet == 0


def test_kaksinpelin_kierros_kayttaa_annettua_toista_siirtoa():
    peli = KPSPelaajaVsPelaaja()

    assert peli.pelaa_kierros("k", "p") == ("p", TOKA)


def test_kaksinpelin_virheellinen_toinen_siirto_hylataan():
    peli = KPSPelaajaVsPelaaja()

    assert peli.pelaa_kierros("k", "x") is None
    assert peli.tuomari.ekan_pisteet + peli.tuomari.tokan_pisteet == 0


def test_paattyneessa_pelissa_ei_pelata_kierroksia():
    tekoaly = MuistavaTekoaly("s")
    peli = KPSTekoaly(tekoaly)
    for _ in range(3):
        peli.pelaa_kierros("k")

    assert peli.pelaa_kierros("k") is None
    assert len(tekoaly.nahdyt) == 3


def test_konsolipeli_paattyy_virheelliseen_siirtoon_kysymatta_tekoalya(monkeypatch, capsys):
    tekoaly = MuistavaTekoaly()
    peli = KPSTekoaly(tekoaly)
    syotteet = iter(["k", "x"])
    monkeypatch.setattr("builtins.input", lambda _: next(syotteet))

    peli.pelaa()

    assert tekoaly.nahdyt == ["k"]
    assert capsys.readouterr().out.count("Tietokone valitsi: k") == 1
