import random
print("sayı tahmini oyununa hoş geldiniz" )
gizli_sayi=random.randint(1,10)
hak=3
while hak>0:
    tahmin=int(input("tahminini giriniz: "))
    if tahmin==gizli_sayi:
        print("Aferin")
        break
    else:
        print("yanlış")
        hak-=1