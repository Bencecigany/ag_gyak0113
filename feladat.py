from Covid import Covid


def beolvasas():
    betegek = []
    f = open("acsop.txt", "r", encoding="utf8")
    f.readline()
    sorok = f.readlines()
    f.close()
    for i in range(len(sorok)):
        soradatok = sorok[i].split("@")
        covid = Covid(soradatok[0], soradatok[1], soradatok[2], soradatok[3])
        betegek.append(covid)
    return betegek


def adatok_szama(lista):
    print(f"III/A\n\tA betegek száma: {len(lista)}.")


