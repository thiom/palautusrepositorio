def _lue_luku(lue_syote):
    try:
        return int(lue_syote())
    except ValueError:
        return 0


class Operaatio:
    def __init__(self, sovelluslogiikka, lue_syote):
        self._sovelluslogiikka = sovelluslogiikka
        self._lue_syote = lue_syote
        self._edelliset_arvot = []

    def suorita(self):
        self._edelliset_arvot.append(self._sovelluslogiikka.arvo())
        self._suorita()

    def kumoa(self):
        self._sovelluslogiikka.aseta_arvo(self._edelliset_arvot.pop())

    def _suorita(self):
        raise NotImplementedError


class Summa(Operaatio):
    def _suorita(self):
        self._sovelluslogiikka.plus(_lue_luku(self._lue_syote))


class Erotus(Operaatio):
    def _suorita(self):
        self._sovelluslogiikka.miinus(_lue_luku(self._lue_syote))


class Nollaus(Operaatio):
    def _suorita(self):
        self._sovelluslogiikka.nollaa()
