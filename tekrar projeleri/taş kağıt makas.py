import random
print("oyun başlıyor")
print("1-taş 2-kağıt 3-makas")
pc_secim=random.randint(1,3)
benim_secimim=int(input("seçimin (1-2-3):"))
print("bilgisayarın seçimi",pc_secim)
if pc_secim==benim_secimim:
    print("berabere")
elif benim_secimim==1 and pc_secim ==3:
    print("kazandım")
elif benim_secimim==2 and pc_secim==1:
    print("kazandım")
elif benim_secimim==3 and pc_secim==2:
    print("kazandın")
else:
    print("kaybettin")