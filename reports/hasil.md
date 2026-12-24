| Model | Akurasi | Precision | Recall | F1 |
|---|---|---|---|---|
| CNN | 0.8271 | 0.8264 | 0.8187 | 0.8155 |
| MobileNetV2 | 0.9797 | 0.9791 | 0.9786 | 0.9786 |
| Ensemble | 0.9793 | 0.9786 | 0.9781 | 0.9779 |

### Analisis hasil
- **MobileNetV2** unggul atas CNN pada data uji dengan selisih F1 macro 16.31 poin (akurasi 97.97% berbanding 82.71%).
- Jumlah parameter: CNN 461,559; MobileNetV2 2,287,447.
- Ensemble: F1 0.9779. Model default di aplikasi (dipilih dari validasi): **Ensemble**.
- CNN: pada epoch terbaik, selisih akurasi train dan validasi -3.5 poin (tidak ada indikasi overfitting yang besar).
- CNN, kelas tersulit: episiotomy_scissors (0.38), mayo_scissors (0.54), stitch_removal_scissors (0.62).
- CNN, paling sering tertukar: episiotomy_scissors ditebak stitch_removal_scissors (48 kali).
- MobileNetV2: pada epoch terbaik, selisih akurasi train dan validasi 1.1 poin (tidak ada indikasi overfitting yang besar).
- MobileNetV2, kelas tersulit: waterbottles (0.93), ampuoles_broken (0.95), mayo_scissors (0.95).
- MobileNetV2, paling sering tertukar: ampoules_full ditebak ampuoles_broken (5 kali).
