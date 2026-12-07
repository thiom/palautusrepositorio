from tuomari import Tuomari

SALLITUT_SIIRROT = ("k", "p", "s")


class KiviPaperiSakset:
    def __init__(self):
        self.tuomari = Tuomari()

    # template-metodi: pelin kulku on kaikille pelityypeille sama
    def pelaa(self):
        while True:
            kierros = self.pelaa_kierros(self._ensimmaisen_siirto())

            if kierros is None:
                break

            tokan_siirto, _ = kierros
            self._kerro_toisen_siirto(tokan_siirto)

            print(self.tuomari)

            if self.tuomari.peli_paattynyt():
                break

        print("Kiitos!")
        print(self.tuomari)

    # pelaa yhden kierroksen; jos toista siirtoa ei anneta, se kysytään
    # pelityypiltä. Palauttaa toisen siirron ja kierroksen tuloksen,
    # tai None jos jompikumpi siirto on virheellinen tai peli on jo päättynyt.
    def pelaa_kierros(self, ekan_siirto, tokan_siirto=None):
        # ensimmäinen siirto tarkistetaan ennen kuin tekoäly näkee sen,
        # jotta virheellinen siirto ei päädy tekoälyn muistiin
        if self.tuomari.peli_paattynyt() or not self._onko_ok_siirto(ekan_siirto):
            return None

        if tokan_siirto is None:
            tokan_siirto = self._toisen_siirto(ekan_siirto)

        if not self._onko_ok_siirto(tokan_siirto):
            return None

        return tokan_siirto, self.tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)

    def _ensimmaisen_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    # tämän metodin toteutus vaihtelee eri pelityypeissä
    def _toisen_siirto(self, ensimmaisen_siirto):
        raise NotImplementedError("Tämä metodi pitää korvata aliluokassa")

    # tekoälypelit kertovat tietokoneen siirron, kaksinpeli ei
    def _kerro_toisen_siirto(self, siirto):
        pass

    def _onko_ok_siirto(self, siirto):
        return siirto in SALLITUT_SIIRROT
