# Tugas Praktikum 2: Membangun Sistem Pakar Sederhana

Sistem Pakar Diagnosa Penyakit Saluran Pernapasan Sederhana menggunakan `Python` dan pustaka `experta` (Forward Chaining).

## Deskripsi Tugas
Program ini dibuat untuk memenuhi tugas membangun sistem pakar sederhana yang mendiagnosis penyakit umum (saluran pernapasan: Flu, Bronkitis, COVID-19) berdasarkan gejala yang dialami oleh pengguna.

## Struktur Kode
- `knowledge_base.py`: Berisi basis pengetahuan (knowledge base) berupa daftar pertanyaan gejala (QUESTIONS) dan data penyakit (DISEASES) peserta deskripsi, gejala khas, level, serta saran.
- `expert_engine.py`: Merupakan *inference engine* (mesin inferensi) memakai pustaka `experta` dengan pendekatan *forward chaining*. Seluruh rule (aturan) diagnosis seperti AND logic dideklarasikan di sini.
- `main.py`: Antarmuka CLI (Command Line Interface) interaktif untuk menjalankan sistem pakar di terminal.
- `app.py`: Antarmuka GUI (Graphical User Interface) interaktif berbasis web menggunakan `Streamlit`.

## Penjelasan Alur Logika (Forward Chaining)
1. **Input Gejala (Facts)**: Sistem menanyakan sejumlah gejala kepada pengguna. Setiap jawaban ("Ya" atau "Tidak") dideklarasikan sebagai fakta (Fact) baru dalam hal ini `GejaleFact`, ke dalam *Working Memory* dari mesin pakar (`experta.KnowledgeEngine`).
2. **Evaluasi Aturan (Rules)**: Mesin pakar (`RespiratoryExpertSystem`) menjalankan operasinya (`engine.run()`). Aturan-aturan (`@Rule`) akan dievaluasi. Jika kombinasi fakta-fakta pada premis (misalnya demam=True AND batuk=True) cocok dengan *Rule* tertentu, maka aturan tersebut terpicu (*triggered*).
3. **Kesimpulan (Inference)**: Ketika suatu *Rule* terpicu, fungsinya dieksekusi, yang berujung pada penambahan penyakit target ke daftar hasil (atau pembuatan fakta baru seperti `DiagnosisFact` untuk *chaining* lanjutan).
4. **Perhitungan Skor**: Sistem menghitung probabilitas / skor kecocokan dengan cara membandingkan jumlah gejala yang dialami dengan total gejala suatu penyakit, serta menambahkan bonus poin jika gejala khas pada penyakit tersebut juga dialami pengguna.
5. **Output Hasil & Saran**: Hasil diagnosis difilter berdasarkan ambang batas (*threshold*) minimum. Penyakit-penyakit yang melampaui *threshold* ditampilkan beserta tingkat keyakinan (skor %), deskripsi penyakit, dan saran tindak lanjut.

## Cara Menjalankan Program

### Cara 1: Menggunakan CLI (Terminal)
```bash
python main.py
```

### Cara 2: Menggunakan Streamlit (Web GUI)
```bash
streamlit run app.py
```
