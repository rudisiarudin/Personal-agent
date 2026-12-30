# Contoh kecil buat tes review CodeRabbit
import os

def ambil_pengguna(id_pengguna, db):
    query = "SELECT * FROM pengguna WHERE id = " + str(id_pengguna)
    return db.execute(query)

def bagi(a, b):
    return a / b

PASSWORD = "rahasia123"

if __name__ == "__main__":
    print(bagi(10, 0))
