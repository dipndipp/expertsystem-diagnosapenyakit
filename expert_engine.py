"""
expert_engine.py
================
Inference engine berbasis experta (forward chaining).

Cara kerja:
  1. Setiap jawaban user diubah jadi GejaleFact dan di-declare ke engine
  2. engine.run() mengevaluasi semua @Rule secara otomatis
  3. Rule yang kondisinya terpenuhi → fungsinya dieksekusi → hasil dicatat
  4. Skor dihitung dari berapa banyak gejala penyakit yang cocok

Pola Rule yang dipakai:
  @Rule(GejaleFact(nama="x", nilai=True), ...)  → AND logic (semua harus True)
  NOT(GejaleFact(...))                           → kondisi negasi
"""

from experta import *
from knowledge_base import DISEASES


# ─────────────────────────────────────────────
# FACT DEFINITIONS
# ─────────────────────────────────────────────

class GejaleFact(Fact):
    """
    Menyimpan satu gejala dari user.
      nama  (str)  : nama gejala, contoh "demam"
      nilai (bool) : True = ada, False = tidak ada
    """
    pass


class DiagnosisFact(Fact):
    """
    Fact yang di-declare oleh engine sendiri setelah Rule match.
    Berguna untuk chaining — hasil Rule bisa jadi kondisi Rule lain.
      nama       (str) : nama penyakit
      confidence (str) : "high" atau "medium"
    """
    pass


# ─────────────────────────────────────────────
# KNOWLEDGE ENGINE
# ─────────────────────────────────────────────

class RespiratoryExpertSystem(KnowledgeEngine):
    """
    Sistem pakar diagnosa penyakit saluran pernapasan.
    Mendiagnosis: Flu (Influenza), Bronkitis Akut, COVID-19.
    """

    def __init__(self):
        super().__init__()
        # Menyimpan semua diagnosis yang berhasil di-trigger oleh Rule
        self.hasil: list[dict] = []

    # ── HELPER ────────────────────────────────

    def _hitung_skor(self, nama_penyakit: str) -> dict:
        """
        Hitung skor kecocokan antara gejala user dengan gejala penyakit.

        Skor dasar = (gejala cocok / total gejala penyakit) × 100
        Bonus      = tiap gejala khas yang terpenuhi menambah +5 poin
        Skor final = min(skor_dasar + bonus, 100)
        """
        disease      = DISEASES[nama_penyakit]
        semua_gejala = disease["gejala"]
        gejala_khas  = disease["gejala_khas"]

        cocok  = []
        kurang = []
        khas_ok= []

        # Cek tiap gejala penyakit — apakah ada di working memory dengan nilai True?
        for g in semua_gejala:
            aktif = any(
                isinstance(f, GejaleFact)
                and f.get("nama") == g
                and f.get("nilai") is True
                for f in self.facts.values()
            )
            if aktif:
                cocok.append(g)
            else:
                kurang.append(g)

        for g in gejala_khas:
            if g in cocok:
                khas_ok.append(g)

        total       = len(semua_gejala)
        skor_dasar  = round(len(cocok) / total * 100, 1) if total > 0 else 0.0
        bonus       = len(khas_ok) * 5
        skor_final  = min(round(skor_dasar + bonus, 1), 100.0)

        return {
            "nama"      : nama_penyakit,
            "skor"      : skor_final,
            "cocok"     : cocok,
            "kurang"    : kurang,
            "khas_ok"   : khas_ok,
            "deskripsi" : disease["deskripsi"],
            "saran"     : disease["saran"],
            "level"     : disease["level"],
        }

    def _tambah_hasil(self, nama_penyakit: str):
        """Tambahkan diagnosis ke self.hasil — cegah duplikat."""
        sudah_ada = any(h["nama"] == nama_penyakit for h in self.hasil)
        if not sudah_ada:
            self.hasil.append(self._hitung_skor(nama_penyakit))

    # ── RULES: FLU ────────────────────────────
    # Rule dieksekusi jika SEMUA kondisi di dalam @Rule(...) terpenuhi (AND)

    @Rule(
        GejaleFact(nama="demam",      nilai=True),
        GejaleFact(nama="batuk",      nilai=True),
        GejaleFact(nama="nyeri_otot", nilai=True),
    )
    def rule_flu_utama(self):
        """IF demam AND batuk AND nyeri_otot THEN Flu"""
        self._tambah_hasil("Flu (Influenza)")
        self.declare(DiagnosisFact(nama="flu", confidence="high"))

    @Rule(
        GejaleFact(nama="demam",        nilai=True),
        GejaleFact(nama="menggigil",    nilai=True),
        GejaleFact(nama="kelelahan",    nilai=True),
        GejaleFact(nama="sakit_kepala", nilai=True),
    )
    def rule_flu_sistemik(self):
        """IF demam AND menggigil AND kelelahan AND sakit_kepala THEN Flu"""
        self._tambah_hasil("Flu (Influenza)")

    @Rule(
        GejaleFact(nama="demam",             nilai=True),
        GejaleFact(nama="batuk",             nilai=True),
        GejaleFact(nama="sakit_tenggorokan", nilai=True),
        GejaleFact(nama="pilek",             nilai=True),
        NOT(GejaleFact(nama="hilang_penciuman", nilai=True)),
    )
    def rule_flu_ringan(self):
        """IF demam AND batuk AND sakit_tenggorokan AND pilek AND NOT hilang_penciuman THEN Flu"""
        self._tambah_hasil("Flu (Influenza)")

    # ── RULES: BRONKITIS ──────────────────────

    @Rule(
        GejaleFact(nama="batuk_berdahak", nilai=True),
        GejaleFact(nama="nyeri_dada",     nilai=True),
    )
    def rule_bronkitis_utama(self):
        """IF batuk_berdahak AND nyeri_dada THEN Bronkitis"""
        self._tambah_hasil("Bronkitis Akut")
        self.declare(DiagnosisFact(nama="bronkitis", confidence="high"))

    @Rule(
        GejaleFact(nama="batuk_berdahak", nilai=True),
        GejaleFact(nama="mengi",          nilai=True),
    )
    def rule_bronkitis_mengi(self):
        """IF batuk_berdahak AND mengi THEN Bronkitis"""
        self._tambah_hasil("Bronkitis Akut")

    @Rule(
        GejaleFact(nama="batuk",          nilai=True),
        GejaleFact(nama="batuk_berdahak", nilai=True),
        GejaleFact(nama="sesak_napas",    nilai=True),
        GejaleFact(nama="demam",          nilai=True),
        NOT(GejaleFact(nama="hilang_penciuman", nilai=True)),
    )
    def rule_bronkitis_lengkap(self):
        """IF batuk + berdahak + sesak + demam AND NOT hilang_penciuman THEN Bronkitis"""
        self._tambah_hasil("Bronkitis Akut")

    # ── RULES: COVID-19 ───────────────────────

    @Rule(
        GejaleFact(nama="hilang_penciuman", nilai=True),
    )
    def rule_covid_penciuman(self):
        """IF hilang_penciuman THEN COVID-19 (gejala sangat khas)"""
        self._tambah_hasil("COVID-19")
        self.declare(DiagnosisFact(nama="covid", confidence="high"))

    @Rule(
        GejaleFact(nama="demam",        nilai=True),
        GejaleFact(nama="sesak_napas",  nilai=True),
        GejaleFact(nama="kontak_covid", nilai=True),
    )
    def rule_covid_kontak(self):
        """IF demam AND sesak_napas AND kontak_covid THEN COVID-19"""
        self._tambah_hasil("COVID-19")

    @Rule(
        GejaleFact(nama="demam",       nilai=True),
        GejaleFact(nama="batuk",       nilai=True),
        GejaleFact(nama="kelelahan",   nilai=True),
        GejaleFact(nama="sesak_napas", nilai=True),
        GejaleFact(nama="mual",        nilai=True),
    )
    def rule_covid_cluster(self):
        """IF demam + batuk + kelelahan + sesak + mual THEN COVID-19"""
        self._tambah_hasil("COVID-19")

    @Rule(
        GejaleFact(nama="kontak_covid",     nilai=True),
        GejaleFact(nama="hilang_penciuman", nilai=True),
        GejaleFact(nama="demam",            nilai=True),
    )
    def rule_covid_konfirmasi(self):
        """IF kontak + hilang_penciuman + demam THEN COVID-19 (konfirmasi kuat)"""
        self._tambah_hasil("COVID-19")


# ─────────────────────────────────────────────
# FUNGSI UTAMA
# ─────────────────────────────────────────────

def jalankan_diagnosis(jawaban: dict[str, bool]) -> list[dict]:
    """
    Jalankan engine experta dengan jawaban dari user.

    Args:
        jawaban: dict {nama_gejala: True/False}
                 contoh: {"demam": True, "batuk": True, "pilek": False}

    Returns:
        list of dict, tiap item adalah hasil diagnosis satu penyakit,
        diurutkan dari skor tertinggi ke terendah.
    """
    engine = RespiratoryExpertSystem()
    engine.reset()

    # Masukkan semua jawaban sebagai GejaleFact ke working memory
    for nama_gejala, nilai in jawaban.items():
        engine.declare(GejaleFact(nama=nama_gejala, nilai=nilai))

    # Jalankan engine — Rule yang match akan otomatis dieksekusi
    engine.run()

    # Sort dari skor tertinggi
    return sorted(engine.hasil, key=lambda x: x["skor"], reverse=True)