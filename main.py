
import sys
from knowledge_base import QUESTIONS, DISEASES
from expert_engine   import jalankan_diagnosis


# ── ANSI color codes ──
G  = "\033[92m"   # hijau
Y  = "\033[93m"   # kuning
R  = "\033[91m"   # merah
C  = "\033[96m"   # cyan
M  = "\033[90m"   # abu-abu
B  = "\033[1m"    # tebal
X  = "\033[0m"    # reset


def tanya(pertanyaan: str) -> bool:
    """Tampilkan satu pertanyaan, tunggu jawaban y/n."""
    while True:
        print(f"  {M}?{X}  {pertanyaan}", end="")
        jwb = input(f"  {C}(y/n){X}: ").strip().lower()
        if jwb in ("y", "ya", "yes"):
            return True
        if jwb in ("n", "tidak", "no"):
            return False
        print(f"  {Y}Ketik y atau n saja.{X}")


def cetak_garis(n=58):
    print(M + "─" * n + X)


def main():
    # Header
    print()
    print(M + "═" * 58 + X)
    print(f"{B}{C}  RespiraExpert — Sistem Pakar Saluran Pernapasan{X}")
    print(f"{M}  Experta engine · Forward chaining · Python{X}")
    print(M + "═" * 58 + X)
    print()

    # Input threshold
    print(f"  {M}Threshold skor minimum untuk diagnosis (default 40):{X} ", end="")
    try:
        val       = input().strip()
        threshold = float(val) if val else 40.0
    except ValueError:
        threshold = 40.0

    print()
    print(f"  {B}Jawab setiap pertanyaan dengan y (ya) atau n (tidak).{X}")
    cetak_garis()
    print()

    # Kumpulkan semua jawaban
    jawaban: dict[str, bool] = {}
    for nama, pertanyaan in QUESTIONS.items():
        jawaban[nama] = tanya(pertanyaan)

    # Jalankan engine
    print()
    print(f"  {C}Memproses dengan experta engine...{X}")
    hasil = jalankan_diagnosis(jawaban)

    # Tampilkan hasil
    print()
    cetak_garis()
    print(f"{B}  HASIL DIAGNOSIS{X}")
    cetak_garis()

    terdiagnosis = [h for h in hasil if h["skor"] >= threshold]

    if not terdiagnosis:
        print(f"\n  {R}✗ Tidak ada penyakit yang terdiagnosis (threshold {threshold}%).{X}")
        if hasil:
            best = hasil[0]
            print(f"  {M}Skor tertinggi: {best['nama']} ({best['skor']}%){X}")
        print(f"  {M}Coba jawab lebih banyak gejala atau turunkan threshold.{X}\n")
        return

    for i, h in enumerate(terdiagnosis):
        warna = R if h["level"] == "danger" else Y
        print()
        print(f"  {warna}{B}[{i+1}] {h['nama']}{X}  {C}Skor: {h['skor']}%{X}")
        print(f"\n  {M}Keterangan:{X} {h['deskripsi']}")
        print()
        cocok_str = ", ".join(f"{G}{g}{X}" for g in h["cocok"]) or "-"
        print(f"  {M}Gejala cocok:{X} {cocok_str}")
        print()
        print(f"  {Y}{'─'*4} Saran Tindakan {'─'*35}{X}")
        for baris in h["saran"].split("\n"):
            print(f"  {baris}")
        cetak_garis()

    print(f"\n  {M}⚠ Ini hanya diagnosis awal. Selalu konsultasi ke dokter.{X}\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n  {M}Sesi dihentikan.{X}\n")
        sys.exit(0)