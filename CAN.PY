def hesapla(sayı1,sayı2,işlem):
    if işlem == "+":
        return sayı1 + sayı2
    elif işlem == "-":
        return sayı1 - sayı2
    elif işlem == "*":
        return sayı1 * sayı2
    elif işlem == "/":
        if sayı2 == 0:
            return "sıfıra bölünmez"
        else:
            return sayı1 / sayı2
    else:
        return "geçersiz işlem"

while True:
    try:
        sayı1=float(input("1.sayı kaç?"))
        sayı2=float(input("2.sayı kaç?"))
        işlem=input("işlem gir (+,-,*,/)").strip()

        print(hesapla(sayı1,sayı2,işlem))

    except:
        print("lütfen sayı gir")
        continue

    devam=input("devam etmek istiyor musun? (e/h) ")

    if devam == "h":
        break
