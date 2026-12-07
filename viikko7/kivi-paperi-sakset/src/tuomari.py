TASAPELI = "tasapeli"
EKA = "eka"
TOKA = "toka"

# peli päättyy, kun jommallakummalla on vähintään näin monta voittoa
# ja vähintään näin monen voiton johto
VOITTOJA_VAHINTAAN = 3
JOHTO_VAHINTAAN = 2


def saanto():
    return (
        f"voittaja tarvitsee vähintään {VOITTOJA_VAHINTAAN} voittoa"
        f" ja {JOHTO_VAHINTAAN} voiton johdon"
    )


# Luokka pitää kirjaa ensimmäisen ja toisen pelaajan pisteistä sekä tasapelien määrästä.
class Tuomari:
    def __init__(self):
        self.ekan_pisteet = 0
        self.tokan_pisteet = 0
        self.tasapelit = 0

    # kirjaa kierroksen ja palauttaa sen tuloksen: TASAPELI, EKA tai TOKA
    def kirjaa_siirto(self, ekan_siirto, tokan_siirto):
        if self._tasapeli(ekan_siirto, tokan_siirto):
            self.tasapelit = self.tasapelit + 1
            return TASAPELI
        if self._eka_voittaa(ekan_siirto, tokan_siirto):
            self.ekan_pisteet = self.ekan_pisteet + 1
            return EKA
        self.tokan_pisteet = self.tokan_pisteet + 1
        return TOKA

    # palauttaa EKA tai TOKA, jos jompikumpi on voittanut pelin, muuten None
    def voittaja(self):
        if self._voittaa(self.ekan_pisteet, self.tokan_pisteet):
            return EKA
        if self._voittaa(self.tokan_pisteet, self.ekan_pisteet):
            return TOKA
        return None

    def peli_paattynyt(self):
        return self.voittaja() is not None

    def __str__(self):
        return f"Pelitilanne: {self.ekan_pisteet} - {self.tokan_pisteet}\nTasapelit: {self.tasapelit}"

    # sisäinen metodi, joka tarkastaa riittävätkö pisteet pelin voittoon
    def _voittaa(self, omat, vastustajan):
        return omat >= VOITTOJA_VAHINTAAN and omat - vastustajan >= JOHTO_VAHINTAAN

    # sisäinen metodi, jolla tarkastetaan tuliko tasapeli
    def _tasapeli(self, eka, toka):
        if eka == toka:
            return True

        return False

    # sisäinen metodi joka tarkastaa voittaako eka pelaaja tokan
    def _eka_voittaa(self, eka, toka):
        if eka == "k" and toka == "s":
            return True
        elif eka == "s" and toka == "p":
            return True
        elif eka == "p" and toka == "k":
            return True

        return False
