"""
app.py
======
Streamlit UI untuk Sistem Pakar Pernapasan.
"""

import streamlit as st
import time
from knowledge_base import QUESTIONS, DISEASES
from expert_engine import jalankan_diagnosis

# 1. Konfigurasi Dasar
st.set_page_config(
    page_title="Respira AI | Diagnosa Medis",
    page_icon="🩺",
    layout="wide", # Menggunakan layout wide agar kita bisa membagi layar jadi dua sisi
    initial_sidebar_state="expanded", # Memunculkan kembali sidebar
)

st.markdown("""
<style>
/* Modifikasi agar kontainer lebih padat dan tidak boros ruang vertikal */
.block-container {
    padding-top: 1.5rem !important;
    padding-bottom: 1.5rem !important;
}
.warm-text {
    color: #e06c57;
    font-weight: 800;
}
</style>
""", unsafe_allow_html=True)

# ─── SIDEBAR ──────────────────────────────────────────────────
with st.sidebar:
    st.markdown("<h2 class='warm-text'>🩺 Respira AI</h2>", unsafe_allow_html=True)
    st.caption("Sistem Pakar Forward Chaining")
    st.write("---")
    
    st.write("**⚙️ Pengaturan Mesin Ai**")
    threshold = st.slider(
        "Ambang Batas Kecocokan (%)", 
        min_value=20, max_value=90, value=35, step=5,
        help="Sesuaikan ambang batas minimum."
    )
    
    st.write("---")
    st.write("**Database Pengetahuan:**")
    for d in DISEASES:
        st.markdown(f"- {d}")
        
    st.write("---")
    st.caption("Pilih ulang gejala untuk menyegarkan sesi.")

# ─── FORMAT PERTANYAAN (MENGGUNAKAN MULTISELECT) ──────────────
KATEGORI_GEJALA = {
    "🤒 Gejala Utama": ["demam", "demam_tinggi", "batuk", "batuk_berdahak", "sesak_napas"],
    "🤧 Gejala Pendukung": ["nyeri_dada", "mengi", "sakit_tenggorokan", "pilek", "bersin"],
    "🤕 Kondisi Sistemik": ["nyeri_otot", "sakit_kepala", "kelelahan", "menggigil", "mual", "diare"],
    "⚠️ Tanda Khas & Riwayat": ["hilang_penciuman", "kontak_covid"],
}

def bersihkan_teks(gid):
    # Menyaring kalimat "Apakah Anda mengalami ..." menjadi poin lugas
    t = QUESTIONS[gid].replace("Apakah Anda mengalami ", "").replace("Apakah ", "").replace("?", "")
    return t.capitalize()

# ─── LAYOUT DASHBOARD: MEMBAGI LAYAR KIRI & KANAN ────────────
# Dengan cara ini, UI tidak akan memanjang ke bawah, form di kiri, hasil di kanan.

st.markdown("<h1 class='warm-text' style='font-size:32px; padding-bottom:0px; margin-bottom:5px;'>Diagnosis Saluran Pernapasan</h1>", unsafe_allow_html=True)
st.markdown("<p style='color:#8c786a; margin-bottom:25px;'>Konsultasi instan berbasis kecerdasan buatan.</p>", unsafe_allow_html=True)

col_input, col_jarak, col_output = st.columns([1.1, 0.1, 1.4])

jawaban_dict = {gid: False for gid in QUESTIONS}

with col_input:
    st.subheader("📋 Pilih Gejala", anchor=False)
    st.info("Klik kotak di bawah ini dan pilih semua gejala yang sedang Anda alami sekaligus.")
    
    # 4 Multiselect Boxes: Sangat hemat vertikal space! Tidak ada form memanjang.
    for nama_kat, list_gejala in KATEGORI_GEJALA.items():
        terpilih = st.multiselect(
            nama_kat,
            options=list_gejala,
            format_func=bersihkan_teks,
            placeholder="Pilih gejala..."
        )
        for t in terpilih:
            jawaban_dict[t] = True

    st.write("")
    ada_gejala = any(jawaban_dict.values())
    btn_proses = st.button("✨ Analisa Gejala", type="primary", use_container_width=True, disabled=not ada_gejala)

with col_output:
    st.subheader("📊 Hasil Diagnosa", anchor=False)

    if btn_proses:
        with st.spinner("Mesin memproses algoritma..."):
            time.sleep(0.4)
            # Eksekusi engine  
            hasil = jalankan_diagnosis(jawaban_dict)
            st.session_state["hasil"] = hasil
            st.session_state["last_threshold"] = threshold
            st.session_state["aktif"] = sum(1 for v in jawaban_dict.values() if v)

    # Menampilkan area hasil pada kolom kanan
    if "hasil" in st.session_state and st.session_state.get("aktif", 0) > 0:
        hasil = st.session_state["hasil"]
        thr_used = st.session_state["last_threshold"]
        terdiagnosis = [h for h in hasil if h["skor"] >= thr_used]
        
        if terdiagnosis:
            for d in terdiagnosis:
                # Membuat frame native estetik
                with st.container(border=True):
                    # Tampilkan title dan skor di header card
                    c1, c2 = st.columns([3, 1])
                    c1.markdown(f"<h3 style='margin:0; padding:0; color:#4a3f35;'>{d['nama']}</h3>", unsafe_allow_html=True)
                    
                    warna_skor = "#e06c57" if d["level"] == "danger" else "#f7a072"
                    c2.markdown(f"<div style='background-color:{warna_skor}; color:white; padding:4px 0px; text-align:center; border-radius:6px; font-weight:bold;'>Skor: {d['skor']}%</div>", unsafe_allow_html=True)
                    
                    st.write("")
                    st.markdown(f"<div style='color:#5c5046; font-size:15px; margin-bottom:15px;'>{d['deskripsi']}</div>", unsafe_allow_html=True)
                    
                    st.info(f"**Tindakan Medis:**\n\n{d['saran']}")
                    
                    with st.expander("Insight Mesin & Parameter Gejala"):
                        khas = set(d.get("khas_ok", []))
                        st.write("**Gejala Terdeteksi:**")
                        tags = ""
                        for g in d['cocok']:
                            nama = g.replace("_", " ").title()
                            if g in khas:
                                tags += f"<span style='background:#ffe3e0; color:#d94838; padding:3px 8px; border-radius:12px; font-size:12px; margin-right:5px; margin-bottom:5px; display:inline-block'>🔴 {nama} (Khas)</span>"
                            else:
                                tags += f"<span style='background:#e3f5eb; color:#288c56; padding:3px 8px; border-radius:12px; font-size:12px; margin-right:5px; margin-bottom:5px; display:inline-block'>✅ {nama}</span>"
                        st.markdown(tags, unsafe_allow_html=True)
                        
                        st.write("**Penyakit ini memiliki parameter lain yang tidak Anda alami:**")
                        neg_tags = ""
                        for g in d['kurang']:
                            neg_tags += f"<span style='background:#f2efe9; color:#8c786a; padding:3px 8px; border-radius:12px; font-size:12px; margin-right:5px; margin-bottom:5px; display:inline-block; text-decoration:line-through;'>{g.replace('_', ' ').title()}</span>"
                        st.markdown(neg_tags, unsafe_allow_html=True)

        else:
             st.warning(f"Indikator gejala terlalu lemah, tidak merujuk kuat ke penyakit pada threshold {thr_used}%.", icon="⚠️")
             if hasil:
                 terbesar = max(hasil, key=lambda x: x["skor"])
                 st.markdown(f"Penyakit terdekat adalah **{terbesar['nama']}** (Skor **{terbesar['skor']}%**). Coba sesuaikan gejala Anda.")

    elif "hasil" in st.session_state and st.session_state.get("aktif", 0) == 0:
        st.info("Pilih minimal satu gejala dari Menu Input Kiri untuk bisa melakuan pencocokkan sistem pakar.", icon="⬅️")
    
    else:
        # Default state kosong pada area kanan
        st.markdown('''
        <div style="border: 2px dashed #ebdccc; padding: 40px; text-align: center; border-radius: 10px; color:#b09b8e;">
            <div style="font-size: 40px; margin-bottom:10px;">🩺</div>
            <h4 style="margin:0;">Layar Diagnosa Kosong</h4>
            <p style="font-size:14px; margin-top:5px;">Pilih gejala pada kolom form sebelah kiri dan tekan analisa untuk melihat hasilnya di sini.</p>
        </div>
        ''', unsafe_allow_html=True)