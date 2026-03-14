print("kantin kasa"),
tost_fiyat=100
ayran_fiyat=25

tost_adet=int(input("Kaç tost?:"))
ayran_adet=int(input("kaç ayran?:"))
toplam=(tost_adet*tost_fiyat)+(ayran_adet*ayran_fiyat)
print("\n"+"-"*20)
print(f"Toplam Tutar: {toplam}TL")
print("-"*20)