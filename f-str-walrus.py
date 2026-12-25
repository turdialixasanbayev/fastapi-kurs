# f-string

# ism = "Ali"

# yosh = 25

# narx: int = 12500

# print("Ism: " + ism + ", yosh: " + str(yosh))

# print(f"Ism: {ism}, yosh: {yosh}")

# print(f"Chegirma narx: {narx * 0.9:.0f} so'm")

# x = 42

# print(f"{x=}")

# Walrus

# := python 3.8

# not walrus

users = [
    "Ali",
    "vali",
    "jamshid",
]

# usersCount = len(users)

# if usersCount > 2:
#     print(f"Foydalanuvchilar ko'p, {usersCount} ta")

# with walrus tekshirish va qiymatga yuklash

# if (n := len(users)) > 2:
#     print(f"Foydalanuvchilar ko'p, {n} ta")

# while loop va walrus

# while qism := fayl.read(8192):
#     qayta_ishlash(qism)

# while   True:
#     chunk = files.read(8192)

#     if not chunk:
#         break

#     qayta_ishlash(chunk)

        # "" = False

with open("salom.txt", "r", encoding="utf-8") as f:
    while chunk := f.read(10):
        print(f"O'qilgan qism: {chunk}")
