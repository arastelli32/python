skorlar=[]

def en_yuksek(liste):
    en=liste[0]
    for s in liste:
        if s >= en:
            en=s
    return en
for i in range(3):
    skorlar.append(int(input("skor gir")))
print("en yüksek skor:", en_yuksek(skorlar))