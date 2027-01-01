import random


def butun_son_sora(matn, min_v=None, max_v=None):
    while True:
        qiymat = input(matn).strip()
        if not qiymat:
            print("Bo‘sh qoldirib bo‘lmaydi. Iltimos, son kiriting.")
            continue
        try:
            son = int(qiymat)
        except ValueError:
            print("Xato! Harf emas, butun son kiriting.")
            continue
        if min_v is not None and son < min_v:
            print(f"Son kamida {min_v} bo‘lishi kerak.")
            continue
        if max_v is not None and son > max_v:
            print(f"Son ko‘pi bilan {max_v} bo‘lishi kerak.")
            continue
        return son


def oyin_oyna():
    sirli = random.randint(1, 30)
    urinish = 0
    max_urinish = 7
    print("\n1 dan 30 gacha son o‘yladim. 7 ta urinishda toping!")

    while urinish < max_urinish:
        taxmin = butun_son_sora(f"{urinish + 1}-urinish (1–30): ", 1, 30)
        urinish += 1
        if taxmin < sirli:
            print("Kattaroq son!")
        elif taxmin > sirli:
            print("Kichikroq son!")
        else:
            ball = (max_urinish - urinish + 1) * 15
            print(f"🎉 Topdingiz! Urinishlar: {urinish}, Ball: {ball}")
            return ball, urinish

    print(f"Urinishlar tugadi! O‘ylangan son {sirli} edi.")
    return 0, urinish
