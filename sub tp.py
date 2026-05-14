class Karyawan:
    def __init__(self, nama, id_karyawan, gaji_pokok):
        self.nama = nama
        self.id_karyawan = id_karyawan
        self.gaji_pokok = gaji_pokok

    def info(self):
        print(f"Nama    : {self.nama}")
        print(f"ID      : {self.id_karyawan}")
        print(f"Gaji    : Rp{self.gaji_pokok}")

    def hitung_gaji(self):
        return self.gaji_pokok

class Programmer(Karyawan):
    def __init__(self, nama, id_karyawan, gaji_pokok, bonus):
        super().__init__(nama, id_karyawan, gaji_pokok)
        self.bonus = bonus

    def info(self):
        super().info()
        print(f"Bonus   : Rp{self.bonus}")

    def hitung_gaji(self):
        return self.gaji_pokok + self.bonus

    def pekerjaan(self):
        print("Tugas   : Membuat dan memperbaiki program")


class Designer(Karyawan):
    def __init__(self, nama, id_karyawan, gaji_pokok, bonus):
        super().__init__(nama, id_karyawan, gaji_pokok)
        self.bonus = bonus

    def info(self):
        super().info()
        print(f"Bonus   : Rp{self.bonus}")

    def hitung_gaji(self):
        return self.gaji_pokok + self.bonus

    def pekerjaan(self):
        print("Tugas   : Membuat desain UI/UX dan grafis")


class Manager(Karyawan):
    def __init__(self, nama, id_karyawan, gaji_pokok, tunjangan):
        super().__init__(nama, id_karyawan, gaji_pokok)
        self.tunjangan = tunjangan

    def info(self):
        super().info()
        print(f"Bonus   : Rp{self.tunjangan}")

    def hitung_gaji(self):
        return self.gaji_pokok + self.tunjangan

    def pekerjaan(self):
        print("Tugas   : Mengatur dan mengawasi tim")


def tampilkan_karyawan(karyawan):
    karyawan.info()
    karyawan.pekerjaan()
    print(f"Total   : Rp{karyawan.hitung_gaji()}")
    print("-" * 35)


data = [
    Programmer("rafly", "PR001", 9000000, 1500000),
    Designer("ahmed", "DS002", 6500000, 1000000),
    Manager("vikram", "MN003", 8000000, 300000)
]

for karyawan in data:
    tampilkan_karyawan(karyawan)