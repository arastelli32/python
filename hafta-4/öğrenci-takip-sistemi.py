from operator import truediv


def ortalama_hesapla(notlar):
    return sum(notlar) / len(notlar)
oğrenciler=[]
while True:
    ad=input("öğrencinin adı(q çıkışı):")
    if ad=="q":
        break
    notlar=[]
    for i in range(3):
        notlar.append(int(input("not gir")))
    ort=ortalama_hesapla(notlar)
    oğrenciler.append((ad,ort))
for o in oğrenciler:
    if o[1]>=70:
        print(o[0], "başarılı",o[1])
    else:
        print(o[0], "başarısız",o[1])