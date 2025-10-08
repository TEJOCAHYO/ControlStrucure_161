a = float(input("masukan angka pertama: "))
b = float(input("masukan angka kedua: "))
c = float(input("masukan angka ketiga: "))

if a >=b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = print("Tidak ada angka terbesar")

    print("Agka terbesar adalah ", largest)