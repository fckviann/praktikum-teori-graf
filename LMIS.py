#TREE
class Node:
    def __init__(self, nilai):
        self.nilai = nilai
        self.anak = []


#BUAT TREE DARI DERET ANGKA
def bangun_tree(deret, indeks_sekarang=-1, nilai_sekarang=None):
    node_saat_ini = Node(nilai_sekarang)

    #Cek semua angka yang berada di sebelah kanan indeks_sekarang
    for i in range(indeks_sekarang + 1, len(deret)):
        angka_kandidat = deret[i]

        #Jika masih di root atau angka kandidat lebih besar dari angka saat ini
        if nilai_sekarang is None or angka_kandidat > nilai_sekarang:
            cabang_anak = bangun_tree(deret, i, angka_kandidat)
            node_saat_ini.anak.append(cabang_anak)

    return node_saat_ini


#MENCARI TERPANJANG
def cari_semua_lmis(node, jalur_sementara=None, hasil_terpanjang=None):
    if jalur_sementara is None:
        jalur_sementara = []
    if hasil_terpanjang is None:
        hasil_terpanjang = []

    #Masukkan nilai node ke jalur (kecuali Root karena Root kosong)
    if node.nilai is not None:
        jalur_sementara = jalur_sementara + [node.nilai]

    #Jika node sudah sampai leaf
    if len(node.anak) == 0:
        if len(jalur_sementara) > 0:
            if len(hasil_terpanjang) == 0:
                hasil_terpanjang.append(jalur_sementara)
            else:
                panjang_maks = len(hasil_terpanjang[0])
                if len(jalur_sementara) > panjang_maks:
                    hasil_terpanjang.clear()
                    hasil_terpanjang.append(jalur_sementara)
                elif len(jalur_sementara) == panjang_maks:
                    hasil_terpanjang.append(jalur_sementara)
        return hasil_terpanjang

    #Search setiap cabang anak ke bawah
    for anak in node.anak:
        cari_semua_lmis(anak, jalur_sementara, hasil_terpanjang)

    return hasil_terpanjang



#VISUALISASI TREE & MENU UTAMA
def tampilkan_tree(node, awalan="", apakah_terakhir=True):
    label = "ROOT" if node.nilai is None else str(node.nilai)

    if node.nilai is None:
        print(label)
    else:
        sambungan = "└── " if apakah_terakhir else "├── "
        print(awalan + sambungan + label)
        awalan += "    " if apakah_terakhir else "│   "

    jumlah_anak = len(node.anak)
    for indeks, anak in enumerate(node.anak):
        is_last = (indeks == jumlah_anak - 1)
        tampilkan_tree(anak, awalan, is_last)



def main():
    while True:
        print(" PROGRAM LARGEST MONOTONICALLY INCREASING SUBSEQUENCE")
        print("1. Gunakan contoh bawaan slide (4 1 13 7 0 2 8 11 3)")
        print("2. Masukkan deret angka secara manual")
        print("0. Keluar")

        pilihan = input("\nPilih menu (0-2): ").strip()

        if pilihan == "0":
            print("Program selesai.")
            break

        try:
            if pilihan == "1":
                deret = [4, 1, 13, 7, 0, 2, 8, 11, 3]
            elif pilihan == "2":
                deret = [int(x) for x in input("Masukkan deret angka (pisahkan dengan spasi): ").split()]
                if not deret:
                    print("[Error] Input tidak boleh kosong!")
                    continue
            else:
                print("[Error] Pilihan menu tidak valid.")
                continue

            #utama
            root = bangun_tree(deret)
            hasil = cari_semua_lmis(root)

            print(f"\nDeret Input     : {deret}")
            print(f"Panjang Maksimal: {len(hasil[0])} elemen")
            print(f"Jumlah Solusi   : {len(hasil)} jalur terpanjang")
            print("\nHasil LMIS:")
            for i, jalur in enumerate(hasil, start=1):
                print(f"  {i}. {' -> '.join(map(str, jalur))}")

            lihat_pohon = input("\nTampilkan struktur Tree di terminal? (y/n): ").strip().lower()
            if lihat_pohon == "y":
                print("\n--- STRUKTUR TREE ---")
                tampilkan_tree(root)

        except ValueError:
            print("[Error] Pastikan semua input berupa bilangan bulat yang dipisah spasi!")


if __name__ == "__main__":
    main()