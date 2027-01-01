# 11-mavzu — Keyingi dars savollariga tayyorgarlik

1. **`main.py` dagi asosiy sikl:** `while True` sikli bo‘lib, foydalanuvchi `0` ni tanlaganda `break` buyrug‘i bilan tugaydi.
2. **`oyin.py` funksiyalari:**
   - `butun_son_sora(matn, min_v, max_v)` — savol matni va chegaralarni qabul qiladi, tekshirilgan `int` sonni qaytaradi.
   - `oyin_oyna()` — parametr olmaydi, `(ball, urinish)` juftligini qaytaradi.
3. **Rekordlar JSON fayli:** `storage.py` dagi `rekord_saqla()` funksiyasi yozadi, `rekordlarni_oqi()` funksiyasi o‘qiydi. Faylda lug‘atlardan iborat **ro‘yxat (`list`)** saqlanadi.
4. **Harf kiritishni ushlash:** `oyin.py` dagi `butun_son_sora()` funksiyasi ichidagi `try: son = int(qiymat)` / `except ValueError:` bloki ushlaydi.
