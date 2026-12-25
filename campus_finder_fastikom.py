
import tkinter as tk
from tkinter import ttk, messagebox
import heapq
import os
from PIL import Image, ImageTk

# ==========================================
# CAMPUS FINDER FASTIKOM UNSIQ
# ==========================================

graf = {}

def tambah_jalur(a, b, jarak):
    graf.setdefault(a, {})[b] = jarak
    graf.setdefault(b, {})[a] = jarak


# ==========================================
# DATA JALUR KAMPUS
# JARAK MASIH ESTIMASI
# ==========================================

# Gerbang UNSIQ 1
tambah_jalur("Gerbang UNSIQ 1", "Jalan Aula Al-A'la", 100)
tambah_jalur("Gerbang UNSIQ 1", "Jalan Perpustakaan", 120)
tambah_jalur("Gerbang UNSIQ 1", "Jalan Kantin", 150)

# Jalur aula
tambah_jalur("Jalan Aula Al-A'la", "Aula Al-A'la", 30)
tambah_jalur("Aula Al-A'la", "Tangga Aula", 20)
tambah_jalur("Tangga Aula", "G.1-11", 10)

# Jalur perpustakaan
tambah_jalur("Jalan Perpustakaan", "Perpustakaan", 40)
tambah_jalur("Perpustakaan", "Tangga Perpustakaan", 20)
tambah_jalur("Tangga Perpustakaan", "G.1-12", 10)

# Jalur kantin
tambah_jalur("Jalan Kantin", "Kantin", 30)
tambah_jalur("Kantin", "Tangga Kantin", 20)
tambah_jalur("Tangga Kantin", "G.2-4", 10)
tambah_jalur("G.2-4", "G.2-5", 5)

# Jalur parkiran dan gedung FASTIKOM
tambah_jalur("Gerbang UNSIQ 1", "Jalan Parkiran", 180)
tambah_jalur("Jalan Parkiran", "Parkiran UNSIQ 2", 50)
tambah_jalur("Parkiran UNSIQ 2", "Tangga Gedung FASTIKOM", 20)

# Lantai 1
tambah_jalur("Tangga Gedung FASTIKOM", "Koridor Lantai 1", 15)
tambah_jalur("Koridor Lantai 1", "G.1-1", 10)
tambah_jalur("G.1-1", "G.1-2", 5)
tambah_jalur("Koridor Lantai 1", "G.1-13", 15)

# Lantai 2
tambah_jalur("Tangga Gedung FASTIKOM", "Koridor Lantai 2", 15)
tambah_jalur("Koridor Lantai 2", "G.2-3", 15)
tambah_jalur("G.2-3", "Lab FAS", 5)
tambah_jalur("Koridor Lantai 2", "Lab INF 1", 20)
tambah_jalur("Lab INF 1", "Lab INF 2", 10)
tambah_jalur("Lab INF 2", "Ruang Dosen", 10)

# Lantai 3
tambah_jalur("Tangga Gedung FASTIKOM", "Koridor Lantai 3", 30)
tambah_jalur("Koridor Lantai 3", "G.3-6", 20)
tambah_jalur("G.3-6", "G.3-7", 5)
tambah_jalur("G.3-7", "G.3-8", 10)
tambah_jalur("G.3-8", "G.3-9", 5)
tambah_jalur("G.3-9", "G.3-10", 5)

# Lab Kom UNSIQ A
tambah_jalur("Gerbang UNSIQ 1", "Lab Kom UNSIQ A", 250)


# ==========================================
# INFORMASI LANTAI
# ==========================================

lantai_ruangan = {
    "Gerbang UNSIQ 1": "Area Kampus",
    "Jalan Aula Al-A'la": "Area Kampus",
    "Aula Al-A'la": "Area Kampus",
    "Tangga Aula": "Area Kampus",
    "Jalan Perpustakaan": "Area Kampus",
    "Perpustakaan": "Area Kampus",
    "Tangga Perpustakaan": "Area Kampus",
    "Jalan Kantin": "Area Kampus",
    "Kantin": "Area Kampus",
    "Tangga Kantin": "Area Kampus",
    "Jalan Parkiran": "Area Kampus",
    "Parkiran UNSIQ 2": "Area Kampus",
    "Tangga Gedung FASTIKOM": "Area Gedung",
    "Koridor Lantai 1": 1,
    "Koridor Lantai 2": 2,
    "Koridor Lantai 3": 3,
    "G.1-1": 1,
    "G.1-2": 1,
    "G.1-11": 1,
    "G.1-12": 1,
    "G.1-13": 1,
    "G.2-3": 2,
    "G.2-4": 2,
    "G.2-5": 2,
    "G.3-6": 3,
    "G.3-7": 3,
    "G.3-8": 3,
    "G.3-9": 3,
    "G.3-10": 3,
    "Lab FAS": 2,
    "Lab INF 1": 2,
    "Lab INF 2": 2,
    "Ruang Dosen": 2,
    "Lab Kom UNSIQ A": "Belum ditentukan"
}


# ==========================================
# PETUNJUK ARAH RUANGAN
# ==========================================

petunjuk = {
    "G.1-1": "Naik tangga dari area parkiran.",
    "G.1-2": "Berada di samping ruang G.1-1.",
    "G.2-3": "Kelas pojok Gedung FASTIKOM lantai 2 arah timur.",
    "Lab FAS": "Di samping tangga gedung arah timur atau sebelah G.2-3.",
    "G.1-11": "Dari Gerbang UNSIQ 1 menuju Aula Al-A'la. "
              "Ambil jalan sebelah kanan aula, turun tangga "
              "di samping kiri aula. Ruangan berada di depan tangga.",
    "G.1-12": "Dari Gerbang UNSIQ 1 menuju perpustakaan. "
              "Turun melalui tangga sebelah kanan gedung. "
              "Ruang berada di sebelah kiri.",
    "G.2-4": "Dari Gerbang UNSIQ 1 menuju kantin, "
             "masuk melalui tangga di sebelah kanan ruang.",
    "G.2-5": "Dari arah kantin, gunakan tangga di sebelah kanan. "
             "Ruangan berada di samping kiri G.2-4.",
    "G.3-6": "Dari Parkiran UNSIQ 2 naik tangga ke lantai 3. "
             "Kelas berada di pojok gedung arah timur.",
    "G.3-7": "Dari Parkiran UNSIQ 2 naik tangga ke lantai 3. "
             "Kelas berada di samping tangga arah timur.",
    "G.3-8": "Dari Parkiran UNSIQ 2 naik tangga ke lantai 3. "
             "Kelas berada di samping WC putri arah selatan.",
    "G.3-9": "Dari Parkiran UNSIQ 2 naik ke lantai 3. "
             "Kelas berada di samping G.3-8 dan G.3-10 arah selatan.",
    "G.3-10": "Dari Parkiran UNSIQ 2 naik ke lantai 3. "
              "Kelas berada di samping G.3-9 dan tangga arah selatan.",
    "Lab INF 1": "Lantai 2 gedung arah selatan, di samping WC putri.",
    "Lab INF 2": "Lantai 2, di sebelah Lab INF 1 dan kiri ruang dosen.",
    "G.1-13": "Petunjuk arah belum tersedia.",
    "Lab Kom UNSIQ A": "Petunjuk arah belum tersedia."
}


# ==========================================
# ALGORITMA DIJKSTRA
# ==========================================

def cari_rute(awal, tujuan):
    jarak = {tempat: float("inf") for tempat in graf}
    sebelumnya = {}

    jarak[awal] = 0
    antrean = [(0, awal)]

    while antrean:
        jarak_sekarang, tempat = heapq.heappop(antrean)

        if tempat == tujuan:
            break

        if jarak_sekarang > jarak[tempat]:
            continue

        for tetangga, bobot in graf[tempat].items():
            jarak_baru = jarak_sekarang + bobot

            if jarak_baru < jarak[tetangga]:
                jarak[tetangga] = jarak_baru
                sebelumnya[tetangga] = tempat
                heapq.heappush(
                    antrean, (jarak_baru, tetangga)
                )

    if jarak[tujuan] == float("inf"):
        return None, 0

    rute = [tujuan]

    while rute[-1] != awal:
        rute.append(sebelumnya[rute[-1]])

    rute.reverse()
    return rute, jarak[tujuan]


# ==========================================
# FUNGSI PENCARIAN
# ==========================================

def proses_pencarian():
    awal = pilihan_awal.get()
    tujuan = pilihan_tujuan.get()

    if not awal or not tujuan:
        messagebox.showwarning(
            "Peringatan",
            "Pilih lokasi awal dan tujuan!"
        )
        return

    if awal == tujuan:
        messagebox.showinfo(
            "Informasi",
            "Lokasi awal dan tujuan sama."
        )
        return

    rute, jarak = cari_rute(awal, tujuan)

    hasil.config(state="normal")
    hasil.delete("1.0", tk.END)

    if rute is None:
        hasil.insert(tk.END, "Rute tidak ditemukan.")
        return

    hasil.insert(tk.END, "HASIL PENCARIAN RUTE\n")
    hasil.insert(tk.END, "=" * 40 + "\n\n")
    hasil.insert(tk.END, f"Lokasi awal: {awal}\n")
    hasil.insert(tk.END, f"Tujuan: {tujuan}\n")
    hasil.insert(tk.END, f"Estimasi jarak: {jarak} meter\n\n")
    hasil.insert(tk.END, "PETUNJUK ARAH:\n\n")

    for nomor, tempat in enumerate(rute, 1):
        lantai = lantai_ruangan.get(tempat, "-")
        hasil.insert(
            tk.END,
            f"{nomor}. {tempat} - Lantai {lantai}\n"
        )

    hasil.insert(tk.END, "\nKETERANGAN LOKASI:\n")
    hasil.insert(
        tk.END,
        petunjuk.get(tujuan, "Petunjuk arah belum tersedia.")
    )

    hasil.insert(tk.END, "\n\nRute berhasil ditemukan!")

    hasil.config(state="disabled")


# ==========================================
# RESET
# ==========================================

def reset():
    pilihan_awal.set("")
    pilihan_tujuan.set("")

    hasil.config(state="normal")
    hasil.delete("1.0", tk.END)
    hasil.insert(tk.END, "Silakan pilih lokasi awal dan tujuan.")
    hasil.config(state="disabled")


# ==========================================
# TAMPILAN APLIKASI
# ==========================================

root = tk.Tk()
root.title("CampusFinder FASTIKOM UNSIQ")
root.geometry("800x720")
root.minsize(700, 600)

# ==========================================
# BACKGROUND GAMBAR
# ==========================================

try:
    lokasi_gambar = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "background.jpg"
    )

    gambar = Image.open(lokasi_gambar)
    gambar = gambar.resize((800, 720))
    bg = ImageTk.PhotoImage(gambar)

    label_bg = tk.Label(root, image=bg)
    label_bg.place(x=0, y=0, relwidth=1, relheight=1)

except Exception:
    root.configure(bg="#EAF2FF")


# ==========================================
# FRAME UTAMA
# ==========================================

frame_utama = tk.Frame(
    root,
    bg="#EAF2FF",
    padx=25,
    pady=20
)
frame_utama.place(
    relx=0.5,
    rely=0.5,
    anchor="center",
    relwidth=0.90,
    relheight=0.92
)

judul = tk.Label(
    frame_utama,
    text="CAMPUS FINDER",
    font=("Arial", 25, "bold"),
    bg="#EAF2FF",
    fg="#164477"
)
judul.pack(pady=5)

subjudul = tk.Label(
    frame_utama,
    text="Navigasi Ruangan FASTIKOM UNSIQ",
    font=("Arial", 12),
    bg="#EAF2FF",
    fg="#333333"
)
subjudul.pack(pady=5)

tk.Label(
    frame_utama,
    text="PENCARI RUTE KAMPUS",
    font=("Arial", 12, "bold"),
    bg="#EAF2FF",
    fg="#164477"
).pack(pady=15)


# ==========================================
# FRAME INPUT
# ==========================================

frame = tk.Frame(
    frame_utama,
    bg="white",
    padx=25,
    pady=20
)
frame.pack(fill="x")

tk.Label(
    frame,
    text="Pilih Lokasi Awal:",
    bg="white",
    font=("Arial", 11, "bold")
).pack(anchor="w")

pilihan_awal = ttk.Combobox(
    frame,
    values=list(graf.keys()),
    state="readonly",
    font=("Arial", 11)
)
pilihan_awal.pack(fill="x", pady=10)

pilihan_awal.set("Gerbang UNSIQ 1")

tk.Label(
    frame,
    text="Pilih Lokasi Tujuan:",
    bg="white",
    font=("Arial", 11, "bold")
).pack(anchor="w")

pilihan_tujuan = ttk.Combobox(
    frame,
    values=list(graf.keys()),
    state="readonly",
    font=("Arial", 11)
)
pilihan_tujuan.pack(fill="x", pady=10)


# ==========================================
# TOMBOL
# ==========================================

tombol_frame = tk.Frame(frame, bg="white")
tombol_frame.pack(pady=15)

tk.Button(
    tombol_frame,
    text="CARI RUTE",
    command=proses_pencarian,
    bg="#164477",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=25,
    pady=10
).pack(side="left", padx=8)

tk.Button(
    tombol_frame,
    text="RESET",
    command=reset,
    bg="#D9534F",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=25,
    pady=10
).pack(side="left", padx=8)


# ==========================================
# HASIL PENCARIAN
# ==========================================

frame_hasil = tk.LabelFrame(
    frame_utama,
    text=" HASIL PENCARIAN ",
    bg="white",
    fg="#164477",
    font=("Arial", 11, "bold"),
    padx=15,
    pady=15
)
frame_hasil.pack(fill="both", expand=True, pady=15)

hasil = tk.Text(
    frame_hasil,
    font=("Arial", 11),
    bg="#F5F8FC",
    wrap="word",
    padx=12,
    pady=12
)
hasil.pack(fill="both", expand=True)

hasil.insert(
    tk.END,
    "Selamat datang di CampusFinder!\n\n"
    "Pilih lokasi awal dan tujuan untuk mencari rute."
)
hasil.config(state="disabled")


# ==========================================
# FOOTER
# ==========================================

tk.Label(
    frame_utama,
    text="CampusFinder | FASTIKOM UNSIQ | Python Dijkstra",
    bg="#EAF2FF",
    fg="#555555",
    font=("Arial", 9)
).pack(pady=5)

root.mainloop()
