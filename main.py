# 1
kop = lambda x: x * 5
print(kop(7))

# 2
kop = lambda a, b: a * b
print(kop(4, 6))

# 3
juft_toq = lambda x: "juft" if x % 2 == 0 else "toq"
print(juft_toq(7))
print(juft_toq(10))

# 4
katta = lambda a, b: a if a > b else b
print(katta(10, 7))
print(katta(3, 15))

# 5
uzunlik = lambda name: True if len(name) > 7 else False
uzunlik = lambda name: len(name) > 7

print(uzunlik("Abdulloh"))
print(uzunlik("Ali"))

# 6
uzunlik = lambda s: len(s)
print(uzunlik('salom'))

# 7
musbat_manfiy = lambda x: "musbat" if x > 0 else ("manfiy" if x < 0 else "nol")
print(musbat_manfiy(2))
print(musbat_manfiy(-1))
print(musbat_manfiy(3))

# 8
uchburchak =  lambda asos, balandlik: 0.5 * asos * balandlik
print(uchburchak(10, 6))

# 9
juft = lambda x: x % 2 == 0
print(juft(25))
print(juft(28))

# 10
son_katta = lambda x: x > 10
print(son_katta(5))
print(son_katta(15))

# 11
a_harfi = lambda name: 'a' in name.lower()
print(a_harfi('zuhra'))
print(a_harfi('dilobar'))

# 12
hrflar = lambda s: s.upper()
print(hrflar('salom dunyo'))

# 13
roy = lambda a, b: abs(a - b)
print(roy(4, 10))
print(roy(10,4))

# 14
qiyoslash = lambda a, b: a == b
print(qiyoslash(5, 12))
print(qiyoslash(8, 4))

# 15
bolish_2 =  lambda x: x // 2
print(bolish_2(8))
print(bolish_2(10))
