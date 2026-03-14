gorevler =[]
def menu():
    print("1-Görev ekle")
    print("2-Göster")
    print("3-Çık")
while True:
    menu()
    secim=input("Seçim")
    if secim == "1":
        gorev=input("görev")
        gorevler.append(gorev)
    elif secim=="2":
        for g in gorevler:
            print("_",g)
        print("toplam görev:", len(gorevler))
    elif secim == "3":
        break
