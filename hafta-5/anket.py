evet=0
hayir=0

while True:
    oy=input("evet mi hayır mı?(e/h, q çıkış):")
    if oy == "e":
        evet+=1
    elif oy == "h":
        hayir+=1
    elif oy == "q":
        break
toplam=evet+hayir
print("toplam oy",toplam)

if evet > hayir:
    print("kazandın")
else:
    print("kaybettin")