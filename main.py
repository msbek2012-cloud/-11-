from oyin import oyin_oyna
from storage import rekord_saqla, rekordlarni_oqi


def rekordlarni_korsat():
    rekordlar = rekordlarni_oqi()
    if not rekordlar:
        print("Hozircha rekordlar yo‘q.")
        return
    print("\n--- Eng yaxshi rekordlar ---")
    for i, r in enumerate(rekordlar[:10], 1):
        print(f"{i}. {r['ism']} — {r['ball']} ball ({r['urinish']} urinish)")


def main():
    while True:
        print("\n=== SON TOPISH MINI O‘YINI ===")
        print("1. O‘yinni boshlash")
        print("2. Rekordlarni ko‘rish")
        print("0. Chiqish")
        tanlov = input("Tanlang (0-2): ").strip()

        if not tanlov:
            print("Bo‘sh Enter bosildi. Iltimos, 0, 1 yoki 2 kiriting.")
            continue
        if tanlov == "1":
            ism = input("Ismingiz: ").strip() or "O‘yinchi"
            ball, urinish = oyin_oyna()
            rekord_saqla(ism, ball, urinish)
        elif tanlov == "2":
            rekordlarni_korsat()
        elif tanlov == "0":
            print("Xayr!")
            break
        else:
            print("Noto‘g‘ri buyruq! Faqat 0, 1 yoki 2 raqamini kiriting.")


if __name__ == "__main__":
    main()
