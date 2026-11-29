import argparse


def f():
    # 1. Inisialisasi parser
    parser = argparse.ArgumentParser(description="Script inisialisasi database")

    # 2. Tambahkan argumen --foo
    # Contoh A: Sebagai flag (True jika dipanggil, False jika tidak)
    parser.add_argument("--foo", action="store_true", help="Aktifkan mode foo")

    # Contoh B: Jika --foo membutuhkan nilai (misal: --foo bar)
    # parser.add_argument("--foo", type=str, default="default_val", help="Nilai untuk foo")

    # 3. Baca argumen yang dimasukkan dari terminal
    args = parser.parse_args()

    # 4. Gunakan nilainya
    if args.foo:
        print("Parameter --foo aktif! Menjalankan logika khusus...")
    else:
        print("Menjalankan inisialisasi database standar...")


f()
