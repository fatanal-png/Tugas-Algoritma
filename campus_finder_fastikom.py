
import tkinter as tk
from tkinter import ttk, messagebox
import heapq

# =================================
# DATA RUANGAN GEDUNG FASTIKOM
# =================================

graf = {}

def tambah_jalur(a, b, jarak):
    graf.setdefault(a, {})[b] = jarak
    graf.setdefault(b, {})[a] = jarak

# LANTAI 1
tambah_jalur("Pintu Masuk", "Koridor Lantai 1", 10)
tambah_jalur("Koridor Lantai 1", "Ruang Akademik", 15)
tambah_jalur("Koridor Lantai 1", "Ruang Dosen L1", 20)
tambah_jalur("Koridor Lantai 1", "Laboratorium Komputer 1", 25)
tambah_jalur("Koridor Lantai 1", "Tangga Lantai 1", 20)

# LANTAI 2
tambah_jalur("Tangga Lantai 1", "Tangga Lantai 2", 15)
tambah_jalur("Tangga Lantai 2", "Koridor Lantai 2", 10)
tambah_jalur("Koridor Lantai 2", "Ruang Kelas 201", 15)
tambah_jalur("Koridor Lantai 2", "Ruang Kelas 202", 20)
tambah_jalur("Koridor Lantai 2", "Ruang Dosen L2", 25)
tambah_jalur("Koridor Lantai 2", "Laboratorium Komputer 2", 30)

# LANTAI 3
tambah_jalur("Tangga Lantai 2", "Tangga Lantai 3", 15)
tambah_jalur("Tangga Lantai 3", "Koridor Lantai 3", 10)
tambah_jalur("Koridor Lantai 3", "Ruang Kelas 301", 15)
tambah_jalur("Koridor Lantai 3", "Ruang Kelas 302", 20)
tambah_jalur("Koridor Lantai 3", "Ruang Seminar", 25)
tambah_jalur("Koridor Lantai 3", "Laboratorium Komputer 3", 30)

# =================================
# ALGORITMA DIJKSTRA
# =================================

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


# =================================
# INFORMASI LANTAI
# =================================

lantai_ruangan = {
    "Pintu Masuk": 1,
    "Ruang Akademik": 1,
    "Ruang Dosen L1": 1,
    "Laboratorium Komputer 1": 1,
    "Koridor Lantai 1": 1,
    "Tangga Lantai 1": 1,

    "Tangga Lantai 2": 2,
    "Koridor Lantai 2": 2,
    "Ruang Kelas 201": 2,
    "Ruang Kelas 202": 2,
    "Ruang Dosen L2": 2,
    "Laboratorium Komputer 2": 2,

    "Tangga Lantai 3": 3,
    "Koridor Lantai 3": 3,
    "Ruang Kelas 301": 3,
    "Ruang Kelas 302": 3,
    "Ruang Seminar": 3,
    "Laboratorium Komputer 3": 3
}

# =================================
# FUNGSI PENCARIAN RUTE
# =================================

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

    hasil.delete("1.0", tk.END)

    if rute is None:
        hasil.insert(tk.END, "Rute tidak ditemukan.")
        return

    hasil.insert(tk.END, "HASIL PENCARIAN RUTE\n")
    hasil.insert(tk.END, "=" * 35 + "\n\n")

    hasil.insert(tk.END, f"Lokasi awal: {awal}\n")
    hasil.insert(tk.END, f"Lokasi tujuan: {tujuan}\n")
    hasil.insert(tk.END, f"Total jarak: {jarak} meter\n\n")

    hasil.insert(tk.END, "PETUNJUK ARAH:\n\n")

    for nomor, tempat in enumerate(rute, 1):
        lantai = lantai_ruangan[tempat]

        hasil.insert(
            tk.END,
            f"{nomor}. {tempat} - Lantai {lantai}\n"
        )

    hasil.insert(
        tk.END,
        "\nRute berhasil ditemukan!"
    )


# =================================
# RESET
# =================================

def reset():
    pilihan_awal.set("")
    pilihan_tujuan.set("")
    hasil.delete("1.0", tk.END)


# =================================
# TAMPILAN APLIKASI
# =================================

root = tk.Tk()
root.title("CampusFinder FASTIKOM UNSIQ")
root.geometry("750x680")
root.configure(bg="#EAF2FF")

judul = tk.Label(
    root,
    text="CAMPUS FINDER",
    font=("Arial", 25, "bold"),
    bg="#EAF2FF",
    fg="#164477"
)
judul.pack(pady=(20, 5))

subjudul = tk.Label(
    root,
    text="Pencari Ruangan FASTIKOM UNSIQ",
    font=("Arial", 12),
    bg="#EAF2FF"
)
subjudul.pack(pady=5)

tk.Label(
    root,
    text="GEDUNG FASTIKOM - 3 LANTAI",
    font=("Arial", 12, "bold"),
    bg="#EAF2FF",
    fg="#164477"
).pack(pady=15)

frame = tk.Frame(root, bg="white", padx=25, pady=20)
frame.pack(padx=35, fill="x")

tk.Label(
    frame,
    text="Pilih Lokasi Awal:",
    bg="white",
    font=("Arial", 11)
).pack(anchor="w")

pilihan_awal = ttk.Combobox(
    frame,
    values=list(graf.keys()),
    state="readonly",
    font=("Arial", 11)
)
pilihan_awal.pack(fill="x", pady=10)

tk.Label(
    frame,
    text="Pilih Ruangan Tujuan:",
    bg="white",
    font=("Arial", 11)
).pack(anchor="w")

pilihan_tujuan = ttk.Combobox(
    frame,
    values=list(graf.keys()),
    state="readonly",
    font=("Arial", 11)
)
pilihan_tujuan.pack(fill="x", pady=10)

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

frame_hasil = tk.LabelFrame(
    root,
    text=" HASIL PENCARIAN ",
    bg="white",
    fg="#164477",
    font=("Arial", 11, "bold"),
    padx=15,
    pady=15
)
frame_hasil.pack(padx=35, pady=20, fill="both", expand=True)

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
    "Silakan pilih lokasi awal dan ruangan tujuan."
)

tk.Label(
    root,
    text="CampusFinder | FASTIKOM UNSIQ | Python",
    bg="#EAF2FF",
    fg="#555555"
).pack(pady=8)

root.mainloop()
