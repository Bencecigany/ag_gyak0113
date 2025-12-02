def bevezetes():
    szerepkorok=["varázsló","harcos"]
    nev=input("Kérem, adja meg a nevét: ")
    szerepkor=input("Kérem, adja meg a szerepkörét(varázsló,harcos,) : ").strip().lower()
    életpont=0
    if szerepkor=="varázsló":
        életpont=2
    elif szerepkor=="harcos":
        életpont=10
    else:
        szerepkor="ismeretlen"
        életpont=8
    print("Üdvözöljük a(z) " + szerepkor + " szerepében, " + nev + "!")
    print("Életerő: " + str(életpont))
bevezetes()

