def jumlahkan(num_1: int, num_2: int = 10) -> int:
    """ 
    Fungsi ini digunakan untuk menjumlahkan dua angka.
    
    Parameter:
    num_1 (int): Angka pertama.
    num_2 (int): Angka kedua, defaultnya 10.
    
    Return:
    int: Hasil penjumlahan num_1 dan num_2.
    
    """

    return num_1 + num_2

# Membuat kelas Angka
class Angka:
    def __init__(self, number: int):
        # Atribut 'number' diinisialisasi saat objek dibuat
        self.number = number

    def add_new(self, other_num: int):
        # Memanggil fungsi 'jumlahkan' dengan input atribut 'number' dan parameter 'other_num'
        # Hasilnya disimpan kembali ke dalam atribut 'number'
        self.number = jumlahkan(self.number, other_num)

# 1. Membuat objek dari kelas Angka dengan nilai awal 5
objek_angka = Angka(5)
print("Nilai awal:", objek_angka.number)  # Output: 5

# 2. Memanggil method add_new dan memasukkan angka 20
objek_angka.add_new(20)

# 3. Nilai atribut number sekarang sudah berubah karena hasil penjumlahan (5 + 20)
print("Nilai setelah add_new:", objek_angka.number)  # Output: 25