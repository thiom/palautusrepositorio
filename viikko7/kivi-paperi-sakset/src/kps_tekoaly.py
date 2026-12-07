from kivi_paperi_sakset import KiviPaperiSakset
from tuomari import OLETUS_VOITTOJA


class KPSTekoaly(KiviPaperiSakset):
    # tekoäly injektoidaan, joten sama luokka toimii sekä helpolle
    # että vaikealle tekoälylle
    def __init__(self, tekoaly, voittoja_tarvitaan=OLETUS_VOITTOJA):
        super().__init__(voittoja_tarvitaan)
        self._tekoaly = tekoaly

    def _toisen_siirto(self, ensimmaisen_siirto):
        tokan_siirto = self._tekoaly.anna_siirto()
        self._tekoaly.aseta_siirto(ensimmaisen_siirto)

        return tokan_siirto

    def _kerro_toisen_siirto(self, siirto):
        print(f"Tietokone valitsi: {siirto}")
