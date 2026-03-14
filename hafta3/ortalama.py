
def ortalama(liste):
    toplam=0
    for notu in liste:
     toplam=toplam+notu
     sonuc = toplam / len(liste)
     return sonuc


notlar=[ 100,100,99]
print(ortalama(notlar)) 