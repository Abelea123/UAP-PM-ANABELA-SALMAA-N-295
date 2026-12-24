"""Panduan penanganan per jenis limbah.

Kode warna mengacu pada Permen LHK No. P.56/2015. Pencocokan memakai kata kunci
pada nama kelas; urutan aturan penting (yang lebih spesifik ditaruh di atas).
"""

KUNING_TAJAM = ("Benda tajam (infeksius)", "Safety box kuning", "Tinggi",
                "Jangan tutup ulang jarum atau memegang bagian tajam. Langsung masukkan ke safety box anti tusuk.")
INSTRUMEN = ("Instrumen bedah", "Pakai ulang: kirim ke sterilisasi (CSSD). Sekali pakai: safety box kuning", "Tinggi",
             "Anggap terkontaminasi sampai disterilkan.")
FARMASI = ("Limbah farmasi", "Wadah cokelat", "Sedang",
           "Obat kedaluwarsa dan sisa kemasan obat tidak boleh dibuang ke saluran air atau tempat sampah biasa.")
KIMIA = ("Limbah bahan kimia", "Wadah cokelat", "Sedang",
         "Jangan mencampur sisa bahan kimia yang berbeda.")
INFEKSIUS = ("Limbah infeksius", "Kantong kuning", "Tinggi",
             "Gunakan sarung tangan saat menangani dan jangan dipadatkan dengan tangan.")
DOMESTIK = ("Limbah non-medis", "Kantong hitam (domestik)", "Rendah",
            "Jika terkena darah atau cairan tubuh, perlakukan sebagai limbah infeksius (kantong kuning).")
TIDAK_DIKENAL = ("Belum terpetakan", "Perlakukan sebagai limbah infeksius (kantong kuning)", "Tinggi",
                 "Konfirmasi ke petugas kesehatan lingkungan.")

RULES = [
    (("broken",), KUNING_TAJAM),
    (("syringe", "needle", "scalpel", "blade", "lancet"), KUNING_TAJAM),
    (("forcep", "hemostat", "tweezer", "scissor", "clamp", "retractor", "surgical tool"), INSTRUMEN),
    (("ampoule", "ampule", "vial", "vaccine", "medicine", "tablet", "pill", "capsule", "syrup", "expired", "pharma"), FARMASI),
    (("disinfectant", "chemical", "reagent", "sanitizer"), KIMIA),
    (("glove", "mask", "bandage", "gauze", "cotton", "swab", "tube", "iv "), INFEKSIUS),
    (("water", "organic", "general", "food", "paper", "cardboard"), DOMESTIK),
]


def get_info(class_name: str) -> dict:
    name = class_name.lower().replace("_", " ").replace("-", " ") + " "
    info = next((i for keys, i in RULES if any(k in name for k in keys)), TIDAK_DIKENAL)
    return dict(zip(("kelompok", "wadah", "risiko", "catatan"), info))
