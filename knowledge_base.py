

# ─────────────────────────────────────────────
# PERTANYAAN PER GEJALA
# Key   = nama field Fact (dipakai di expert_engine.py)
# Value = kalimat tanya yang ditampilkan ke user
# ─────────────────────────────────────────────
QUESTIONS: dict[str, str] = {
    # Gejala utama
    "demam"            : "Apakah Anda mengalami demam (suhu > 37.5°C)?",
    "demam_tinggi"     : "Apakah demamnya tinggi (> 39°C)?",
    "batuk"            : "Apakah Anda mengalami batuk?",
    "batuk_berdahak"   : "Apakah batuknya berdahak / berlendir?",
    "sesak_napas"      : "Apakah Anda mengalami sesak napas?",
    # Gejala pendukung
    "nyeri_dada"       : "Apakah Anda merasakan nyeri atau rasa berat di dada?",
    "mengi"            : "Apakah napas Anda berbunyi 'ngik-ngik' (mengi/wheezing)?",
    "sakit_tenggorokan": "Apakah tenggorokan Anda terasa sakit atau gatal?",
    "pilek"            : "Apakah Anda mengalami pilek / hidung tersumbat?",
    "bersin"           : "Apakah Anda sering bersin-bersin?",
    # Gejala sistemik
    "nyeri_otot"       : "Apakah Anda merasakan nyeri otot atau pegal-pegal?",
    "sakit_kepala"     : "Apakah Anda mengalami sakit kepala?",
    "kelelahan"        : "Apakah Anda merasa sangat lemas / kelelahan?",
    "menggigil"        : "Apakah Anda mengalami menggigil?",
    "mual"             : "Apakah Anda merasakan mual?",
    "diare"            : "Apakah Anda mengalami diare?",
    # Tanda khas & riwayat
    "hilang_penciuman" : "Apakah Anda mengalami hilang penciuman atau hilang perasa?",
    "kontak_covid"     : "Apakah Anda pernah kontak dengan pasien COVID-19 terkonfirmasi?",
}

# ─────────────────────────────────────────────
# DATA PENYAKIT
#
# "gejala"      : semua gejala yang relevan untuk penyakit ini
# "gejala_khas" : gejala yang sangat identik dengan penyakit ini
#                 (diberi bonus skor jika terpenuhi)
# "level"       : "warning" atau "danger" (untuk warna UI)
# ─────────────────────────────────────────────
DISEASES: dict[str, dict] = {

    "Flu (Influenza)": {
        "gejala": [
            "demam", "batuk", "nyeri_otot", "sakit_kepala",
            "kelelahan", "menggigil", "pilek", "sakit_tenggorokan",
        ],
        "gejala_khas": ["nyeri_otot", "menggigil", "demam_tinggi"],
        "deskripsi": (
            "Influenza adalah infeksi virus yang menyerang sistem pernapasan. "
            "Ditandai dengan onset mendadak, demam tinggi, dan nyeri otot yang kuat."
        ),
        "saran": (
            "• Istirahat cukup minimal 5–7 hari\n"
            "• Perbanyak minum cairan hangat\n"
            "• Konsumsi paracetamol untuk menurunkan demam\n"
            "• Hindari kontak dengan orang lain agar tidak menular\n"
            "• Segera ke dokter jika demam > 39°C lebih dari 3 hari"
        ),
        "level": "warning",
    },

    "Bronkitis Akut": {
        "gejala": [
            "batuk", "batuk_berdahak", "nyeri_dada", "kelelahan",
            "demam", "mengi", "sesak_napas",
        ],
        "gejala_khas": ["batuk_berdahak", "nyeri_dada", "mengi"],
        "deskripsi": (
            "Bronkitis akut adalah peradangan pada saluran bronkus. "
            "Gejala utama adalah batuk produktif berdahak yang berlangsung 1–3 minggu."
        ),
        "saran": (
            "• Istirahat total dan hindari asap rokok\n"
            "• Gunakan humidifier atau uap hangat untuk melegakan pernapasan\n"
            "• Minum banyak air putih untuk mengencerkan dahak\n"
            "• Konsultasi dokter — mungkin perlu bronkodilator\n"
            "• Jika dahak berwarna hijau/kuning pekat, segera ke dokter untuk antibiotik"
        ),
        "level": "warning",
    },

    "COVID-19": {
        "gejala": [
            "demam", "batuk", "sesak_napas", "kelelahan",
            "hilang_penciuman", "nyeri_otot", "sakit_kepala",
            "mual", "diare", "kontak_covid",
        ],
        "gejala_khas": ["hilang_penciuman", "sesak_napas", "kontak_covid"],
        "deskripsi": (
            "COVID-19 adalah penyakit infeksi virus SARS-CoV-2. "
            "Gejala khasnya meliputi hilang penciuman/perasa dan sesak napas. "
            "Tingkat keparahan bervariasi dari ringan hingga kritis."
        ),
        "saran": (
            "• SEGERA lakukan tes PCR/antigen untuk konfirmasi\n"
            "• Isolasi mandiri minimal 5–10 hari\n"
            "• Pantau saturasi oksigen secara berkala (normal ≥ 95%)\n"
            "• Perbanyak istirahat dan konsumsi vitamin C, D, Zinc\n"
            "• Segera ke IGD jika sesak napas memburuk atau SpO2 < 94%"
        ),
        "level": "danger",
    },
}