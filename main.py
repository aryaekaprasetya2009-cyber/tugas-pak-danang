username_benar = "aryakjawak"
password_benar = "300309"

data_game = []

def login():
    print("---- LOGIN ----")
    while True:
        user = input("Username: ")
        pw = input("Password: ")

        if user == username_benar and pw == password_benar:
            print("Login berhasil!\n")
            break
        else:
            print("Username atau password salah!\n")

def tambah_data():
    nama_game = input("Nama Game: ")
    genre = input("Genre Game: ")
    platform = input("Platform (PC / PS / Mobile): ")

    game = {
        "nama_game": nama_game,
        "genre": genre,
        "platform": platform
    }

    data_game.append(game)
    print("Game berhasil ditambahkan!")

def lihat_data():
    if len(data_game) == 0:
        print("Belum ada koleksi game.")
    else:
        print("\n---- KOLEKSI GAME ----")
        for i, g in enumerate(data_game, start=1):
            print(f"{i}. {g['nama_game']} - {g['genre']} - {g['platform']}")

def edit_data():
    lihat_data()

    if len(data_game) > 0:
        nomor = int(input("Pilih nomor game: ")) - 1

        if nomor < len(data_game):
            nama_game = input("Nama Game baru: ")
            genre = input("Genre baru: ")
            platform = input("Platform baru: ")

            data_game[nomor]["nama_game"] = nama_game
            data_game[nomor]["genre"] = genre
            data_game[nomor]["platform"] = platform

            print("Data game berhasil diupdate!")

def hapus_data():
    lihat_data()

    if len(data_game) > 0:
        nomor = int(input("Pilih nomor game yang ingin dihapus: ")) - 1

        if nomor < len(data_game):
            data_game.pop(nomor)
            print("Game berhasil dihapus!")

def menu():
    while True:
        print("\n---- MENU KOLEKSI GAME ----")
        print("1. Tambah Game")
        print("2. Lihat Koleksi Game")
        print("3. Edit Game")
        print("4. Hapus Game")
        print("5. Logout / Keluar")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            tambah_data()
        elif pilih == "2":
            lihat_data()
        elif pilih == "3":
            edit_data()
        elif pilih == "4":
            hapus_data()
        elif pilih == "5":
            print("Logout berhasil.")
            break
        else:
            print("Menu tidak tersedia!")

login()
menu()

print("Program selesai.")
