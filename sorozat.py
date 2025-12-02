import random

lista = []

def general():
    global lista
    lista = []
    print("II/A, B, C:")
    print("\t", end="")

    for i in range(7):
        szam = random.randint(0, 1)
        lista.append(szam)

        if szam == 1:
            print("FEJ", end="")
        else:
            print("ÍRÁS", end="")

        if i < 6:
            print("-", end="")

    print()

def fejek_szama():
    db = 0
    for elem in lista:
        if elem == 1:
            db = db + 1
    return db

def konzol_kiir():
    db = fejek_szama()
    print("\nII/D, E:")
    print("\tA fejek száma:", db, ".")

def file_kiir():
    db = fejek_szama()
    f = open("fejek.txt", "w", encoding="utf-8")
    f.write("II/F:\n\n\tA fejek száma: " + str(db) + ".")
    f.close()
    print("\nII/F:")
    print("\tA fejek.txt tartalma kiírva.")