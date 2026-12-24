import json
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st
from PIL import Image, ImageOps

from waste_info import get_info

ROOT = Path(__file__).parent
MODELS, REPORTS = ROOT / "models", ROOT / "reports"
FILES = {"MobileNetV2": "mobilenetv2.keras", "CNN": "cnn.keras"}

st.set_page_config(page_title="MedWaste AI", page_icon="♻️", layout="wide")


@st.cache_resource(show_spinner="Memuat model...")
def load_model(name):
    import tensorflow as tf
    return tf.keras.models.load_model(MODELS / FILES[name], compile=False)


def preprocess(img, size):
    """Sama persis dengan preprocessing di notebook."""
    img = ImageOps.exif_transpose(img).convert("RGBA")
    bg = Image.new("RGBA", img.size, "white")
    img = Image.alpha_composite(bg, img).convert("RGB").resize((size, size), Image.BILINEAR)
    return np.asarray(img, dtype="float32")[None]


def predict(x, choice):
    names = list(FILES) if choice == "Ensemble" else [choice]
    return np.mean([load_model(n).predict(x, verbose=0)[0] for n in names], axis=0)


def pretty(name):
    return name.replace("_", " ").strip().title()


st.title("♻️ MedWaste AI")
st.caption("Klasifikasi Jenis Limbah Medis Menggunakan CNN dan MobileNetV2")

meta_path = MODELS / "meta.json"
missing = [f for f in [*FILES.values(), "meta.json"] if not (MODELS / f).exists()]
if missing:
    st.error("Model belum ada di folder `models/`: " + ", ".join(missing)
             + ". Jalankan `notebook.ipynb` lalu salin hasilnya.")
    st.stop()

meta = json.loads(meta_path.read_text())
classes = meta["classes"]

t_klas, t_panduan, t_banding, t_tentang = st.tabs(
    ["🔍 Klasifikasi", "📋 Panduan", "📊 Perbandingan Model", "ℹ️ Tentang"])

with t_klas:
    options = ["MobileNetV2", "CNN", "Ensemble"]
    choice = st.radio("Model", options, index=options.index(meta["best_model"]), horizontal=True)
    source = st.radio("Sumber gambar", ["Upload", "Kamera"], horizontal=True)
    file = (st.file_uploader("Pilih foto limbah", type=["jpg", "jpeg", "png", "webp", "bmp"])
            if source == "Upload" else st.camera_input("Ambil foto"))

    if file:
        try:
            img = Image.open(file)
            x = preprocess(img, meta["img_size"])
        except Exception:
            st.error("File tidak bisa dibaca sebagai gambar.")
            st.stop()

        prob = predict(x, choice)
        top = np.argsort(prob)[::-1][:3]
        label, conf = classes[top[0]], float(prob[top[0]])
        info = get_info(label)

        left, right = st.columns(2)
        left.image(ImageOps.exif_transpose(img), width="stretch")
        with right:
            st.subheader(pretty(label))
            st.metric("Tingkat keyakinan", f"{conf:.1%}")
            if conf < 0.6:
                st.warning("Keyakinan rendah. Foto ulang dengan satu objek dan latar polos, atau cek manual.")
            st.markdown(f"**Kelompok:** {info['kelompok']}  \n**Wadah:** {info['wadah']}  \n"
                        f"**Risiko:** {info['risiko']}")
            st.info(info["catatan"])
            st.write("**3 tebakan teratas**")
            for i in top:
                st.progress(float(prob[i]), text=f"{pretty(classes[i])}: {prob[i]:.1%}")
        st.caption(f"Model hanya mengenal {len(classes)} kelas; gambar di luar itu tetap akan "
                   "dipaksa masuk salah satu kelas. Hasil ini alat bantu, bukan keputusan akhir.")

with t_panduan:
    st.write("Kode warna wadah mengacu pada Permen LHK No. P.56/2015.")
    rows = [{"Jenis": pretty(c), **{k.title(): v for k, v in get_info(c).items()}} for c in classes]
    st.dataframe(pd.DataFrame(rows), width="stretch", hide_index=True)

with t_banding:
    csv = REPORTS / "metrics.csv"
    if not csv.exists():
        st.info("Laporan belum ada di folder `reports/`.")
    else:
        df = pd.read_csv(csv, index_col=0)
        st.dataframe(df.style.format("{:.4f}"), width="stretch")
        st.bar_chart(df[["accuracy", "precision", "recall", "f1"]].T, stack=False)
        if (REPORTS / "analysis.md").exists():
            st.markdown((REPORTS / "analysis.md").read_text())
        for title, fname in [("Kurva training CNN", "history_cnn.png"),
                             ("Kurva training MobileNetV2", "history_mobilenetv2.png"),
                             ("Confusion matrix CNN", "cm_cnn.png"),
                             ("Confusion matrix MobileNetV2", "cm_mobilenetv2.png")]:
            if (REPORTS / fname).exists():
                with st.expander(title):
                    st.image(str(REPORTS / fname))

with t_tentang:
    st.markdown(f"""
**Dataset:** [Biomedical Waste Classification Images Dataset](https://www.kaggle.com/datasets/mario78/biomedical-waste-classification-images-dataset) (Kaggle, mario78), folder Raw.

**Jumlah kelas:** {len(classes)} · **Ukuran input:** {meta['img_size']}×{meta['img_size']}

**Model:** CNN yang dilatih dari nol dan MobileNetV2 (transfer learning + fine-tuning).
""")
