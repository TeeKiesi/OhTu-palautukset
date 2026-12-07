class Summa:
    def __init__(self, logiikka, funktio):
        self.logiikka = logiikka
        self.syotefunktio = funktio

    def suorita(self):
        arvo = 0
    
        try:
            arvo = int(self.syotefunktio())
        except Exception:
            pass
        self.logiikka.plus(arvo)

class Erotus:
    def __init__(self, logiikka, funktio):
        self.logiikka = logiikka
        self.syotefunktio = funktio

    def suorita(self):
        arvo = 0
    
        try:
            arvo = int(self.syotefunktio())
        except Exception:
            pass
        self.logiikka.miinus(arvo)

class Nollaus:
    def __init__(self, logiikka, funktio):
        self.logiikka = logiikka
        self.syotefunktio = funktio

    def suorita(self):
        self.logiikka.nollaa()

class Kumoa:
    def __init__(self, logiikka, funktio):
        self.logiikka = logiikka
        self.syotefunktio = funktio

    def suorita(self):
        self.logiikka.kumoa()