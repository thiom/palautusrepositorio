from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly
from tekoaly import Tekoaly
from tekoaly_parannettu import TekoalyParannettu
from tuomari import OLETUS_VOITTOJA


# tehdasfunktio; omassa tiedostossaan, jotta vältetään circular import
def luo_peli(tyyppi, voittoja_tarvitaan=OLETUS_VOITTOJA):
    if tyyppi == "a":
        return KPSPelaajaVsPelaaja(voittoja_tarvitaan)
    if tyyppi == "b":
        return KPSTekoaly(Tekoaly(), voittoja_tarvitaan)
    if tyyppi == "c":
        return KPSTekoaly(TekoalyParannettu(10), voittoja_tarvitaan)

    return None
