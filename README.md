# MedWaste AI: Klasifikasi Jenis Limbah Medis Menggunakan CNN dan MobileNetV2

## Deskripsi Proyek
**Latar belakang.** Limbah medis harus dipilah sejak dari sumbernya. Benda tajam dan limbah infeksius yang
salah wadah berisiko melukai dan menularkan penyakit kepada petugas. Pemilahan manual bergantung pada
ketelitian tiap orang.

**Tujuan.** Membangun aplikasi web yang mengenali jenis limbah medis dari foto, menampilkan saran wadah
pembuangan, dan membandingkan CNN dengan MobileNetV2.

## Dataset
[Biomedical Waste Classification Images Dataset](https://www.kaggle.com/datasets/mario78/biomedical-waste-classification-images-dataset)
(Kaggle, mario78). Folder `Raw` digunakan.

Preprocessing: duplikat identik dibuang, konversi ke RGB, ubah ukuran ke 224×224, split stratified 70/15/15.
Augmentasi: flip, rotasi, zoom, translasi, kontras. Jika total data di bawah 5.000, salinan augmentasi
ditambahkan ke data latih.

## Instalasi
Butuh Python 3.10 sampai 3.13.

```bash
pip install pdm
pdm install
pdm run streamlit run app.py
```

Training: buka `notebook.ipynb` di Google Colab (GPU T4) lalu *Run all*. Ekstrak `hasil_training.zip`
ke folder proyek sehingga `models/`, `reports/`, dan `requirements.txt` terisi.

## Deskripsi Model
| Model | Arsitektur | Training |
|---|---|---|
| CNN | 4 blok Conv-BatchNorm-ReLU-MaxPool (32 sampai 256 filter), GlobalAveragePooling, Dense 256, Dropout 0.4 | Dari nol, Adam 1e-3 |
| MobileNetV2 | Backbone ImageNet, GlobalAveragePooling, Dropout 0.3, Dense softmax | Kepala klasifikasi (1e-3), lalu fine-tuning 40 layer terakhir (1e-5) |

Keduanya memakai class weight, early stopping, dan penurunan learning rate. Aplikasi juga menyediakan
**Ensemble** (rata-rata probabilitas).

## Hasil dan Analisis
<!-- Ganti baris di bawah dengan isi reports/hasil.md setelah training -->
_Diisi setelah training._

| CNN | MobileNetV2 |
|---|---|
| ![](reports/history_cnn.png) | ![](reports/history_mobilenetv2.png) |
| ![](reports/cm_cnn.png) | ![](reports/cm_mobilenetv2.png) |

## Demo
Tautan: _diisi setelah deploy_

## Batasan
Model hanya mengenal kelas yang ada di dataset. Hasilnya alat bantu, bukan pengganti petugas.
