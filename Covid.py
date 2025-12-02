# Sorszám@Nem@Kor@Alapbetegségek

class Covid:
    def __init__(self, sorszam, nem, kor, alapbetegseg):
        self.sorszam = int(sorszam)
        self.nem = nem
        self.kor = int(kor)
        # ha az utolsó szöveg
        self.alapbetegseg = alapbetegseg.strip()
