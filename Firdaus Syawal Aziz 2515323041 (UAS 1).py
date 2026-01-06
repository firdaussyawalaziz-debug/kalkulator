def penjumlahan(a, b):
    return a + b

def pengurangan(a, b):
    return a - b

def perkalian(a, b):
    return a * b

def pembagian(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: Pembagian dengan nol tidak diperbolehkan"

def tampilkan_menu():
    print("===== MENU KALKULATOR =====")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")
    print("5. Keluar")

while True:
    tampilkan_menu()
    pilihan = input("Pilih menu (1-5): ")

    if pilihan == '5':
        print("Terima kasih telah menggunakan kalkulator.")
        break

    try:
        bil1 = float(input("Masukkan bilangan pertama: "))
        bil2 = float(input("Masukkan bilangan kedua: "))
    except ValueError:
        print("Input tidak valid. Harap masukkan angka.")
        continue

    if pilihan == '1':
        hasil = penjumlahan(bil1, bil2)
        print("Hasil penjumlahan:", hasil)
    elif pilihan == '2':
        hasil = pengurangan(bil1, bil2)
        print("Hasil pengurangan:", hasil)
    elif pilihan == '3':
        hasil = perkalian(bil1, bil2)
        print("Hasil perkalian:", hasil)
    elif pilihan == '4':
        hasil = pembagian(bil1, bil2)
        print("Hasil pembagian:", hasil)
    else:
        print("Pilihan tidak valid. Silakan pilih antara 1-5.")