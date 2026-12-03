"""Membangun DOCX Praktikum 8 Behavioral State Machine dari template kampus."""
import os
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "Praktikum 8 Behavioral State Machine_3312501104_3312501107.docx")

INK = RGBColor(0x0F, 0x17, 0x2A)
ACCENT = RGBColor(0x1F, 0x6F, 0xEB)
MUTED = RGBColor(0x47, 0x55, 0x69)

doc = Document()

# ------------------------------------------------------------------ page setup
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
sec.top_margin = Cm(2.2)
sec.bottom_margin = Cm(2.0)
sec.left_margin = Cm(2.2)
sec.right_margin = Cm(2.2)

style = doc.styles["Normal"]
style.font.name = "Calibri"
style.font.size = Pt(11)
style.font.color.rgb = INK
style.paragraph_format.space_after = Pt(6)
style.paragraph_format.line_spacing = 1.12

for name in ("Heading 1", "Heading 2", "Heading 3"):
    st = doc.styles[name]
    st.font.name = "Calibri"
    st.font.color.rgb = ACCENT
    st.font.bold = True

# ------------------------------------------------------------------ helpers
def heading(text, size=13.5, before=14, after=6):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(size)
    r.font.color.rgb = ACCENT
    return p

def para(text, size=10.5, italic=False, color=INK, after=6, align=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(after)
    if align is not None:
        p.alignment = align
    r = p.add_run(text)
    r.font.size = Pt(size)
    r.italic = italic
    r.font.color.rgb = color
    return p

def bullet(text, size=10.5):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.left_indent = Cm(0.6)
    r = p.add_run(text)
    r.font.size = Pt(size)
    return p

def shade(cell, color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:fill"), color)
    tcPr.append(shd)

def set_cell(cell, value, bold=False, size=9.5, color=INK, align=None):
    cell.text = ""
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.line_spacing = 1.05
    if align is not None:
        p.alignment = align
    r = p.add_run(str(value))
    r.bold = bold
    r.font.size = Pt(size)
    r.font.color.rgb = color

def make_table(headers, rows, widths, header_fill="1F6FEB"):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    hdr = t.rows[0]
    trPr = hdr._tr.get_or_add_trPr()
    cant = OxmlElement("w:cantSplit")
    trPr.append(cant)
    th = OxmlElement("w:tblHeader")
    th.set(qn("w:val"), "true")
    trPr.append(th)
    for i, h in enumerate(headers):
        c = hdr.cells[i]
        c.width = widths[i]
        shade(c, header_fill)
        set_cell(c, h, bold=True, size=9.5, color=RGBColor(0xFF, 0xFF, 0xFF))
    for row in rows:
        r = t.add_row()
        rp = r._tr.get_or_add_trPr()
        rp.append(OxmlElement("w:cantSplit"))
        for i, val in enumerate(row):
            c = r.cells[i]
            c.width = widths[i]
            set_cell(c, val, size=9.3, align=WD_ALIGN_PARAGRAPH.CENTER if i in (0, 3) and len(headers) == 4 else None)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def picture(name, width_cm, caption):
    path = os.path.join(BASE, name)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(2)
    p.add_run().add_picture(path, width=Cm(width_cm))
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_after = Pt(8)
    r = cap.add_run(caption)
    r.italic = True
    r.font.size = Pt(9)
    r.font.color.rgb = MUTED

def add_page_number(paragraph):
    run = paragraph.add_run()
    f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
    it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = "PAGE"
    f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "end")
    run._r.append(f1); run._r.append(it); run._r.append(f2)
    run.font.size = Pt(8.5)
    run.font.color.rgb = MUTED

# header / footer
hp = sec.header.paragraphs[0]
hp.text = "Praktikum 8 — Behavioral State Machine  |  PBLIF3-PA04  |  Cryptonize Web"
hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
for r in hp.runs:
    r.font.size = Pt(8)
    r.font.color.rgb = MUTED

fp = sec.footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = fp.add_run("Halaman ")
r.font.size = Pt(8.5); r.font.color.rgb = MUTED
add_page_number(fp)

# ------------------------------------------------------------------ judul
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(0)
r = p.add_run("PRAKTIKUM 8")
r.bold = True; r.font.size = Pt(20); r.font.color.rgb = INK

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(2)
r = p.add_run("BEHAVIORAL STATE MACHINE")
r.bold = True; r.font.size = Pt(16); r.font.color.rgb = ACCENT

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(12)
r = p.add_run("Mata Kuliah Interaksi Manusia dan Komputer  ·  Teknik Informatika  ·  Politeknik Negeri Batam  ·  2026")
r.font.size = Pt(9.5); r.font.color.rgb = MUTED

# ------------------------------------------------------------------ identitas
heading("Identitas Tim PBL", 12.5, before=0, after=6)
ident = [
    ("Kode Tim PBL", "PBLIF3-PA04"),
    ("Judul PBL", "Cryptonize — Platform Web Edukasi Literasi Aset Kripto dengan Gamifikasi dan Simulasi Trading Real-Time"),
    ("Nama/NIM Ketua Tim", "Joshua Togar Sibuea / 3312501104"),
    ("Nama/NIM Anggota Tim", "Iwan Gayus Pasaribu / 3312501107"),
]
t = doc.add_table(rows=0, cols=2)
t.style = "Table Grid"
t.alignment = WD_TABLE_ALIGNMENT.CENTER
t.autofit = False
for k, v in ident:
    row = t.add_row()
    row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
    row.cells[0].width = Cm(4.6)
    row.cells[1].width = Cm(12.0)
    shade(row.cells[0], "EEF2F7")
    set_cell(row.cells[0], k, bold=True, size=9.8)
    set_cell(row.cells[1], v, size=9.8)
doc.add_paragraph().paragraph_format.space_after = Pt(2)

# ------------------------------------------------------------------ deskripsi
heading("Deskripsi Tugas", 12.5, before=6, after=4)
para("Tugas praktikum 8 menggunakan kasus PBL kelompok, yaitu aplikasi Cryptonize Web. Pekerjaan "
     "dilakukan berkelompok dan dikumpulkan oleh ketua tim. Luaran praktikum ini meliputi: (1) class "
     "diagram PBL, (2) pemilihan dua class/objek paling penting beserta alasannya, (3) dua Behavioral "
     "State Machine yang masing-masing dikerjakan oleh satu anggota tim, dan (4) refleksi pembelajaran.",
     size=10.3)
para("Pembagian pengerjaan: Joshua Togar Sibuea mengerjakan state machine objek Order (alur pesanan "
     "trading), sedangkan Iwan Gayus Pasaribu mengerjakan state machine objek Sesi Kuis (alur pengerjaan "
     "kuis). Kedua diagram diturunkan dari class diagram dan perilaku aktual aplikasi.",
     size=10.3)

# ------------------------------------------------------------------ class diagram
heading("1. Class Diagram PBL", 13, before=12, after=4)
para("Class diagram Cryptonize Web terdiri atas sembilan class inti. User berhubungan satu-ke-satu dengan "
     "Akun, lalu Akun memiliki banyak Order dan Transaksi. Order membaca harga acuan dari Pasar. Di sisi "
     "edukasi, User memiliki Progres belajar; Progres terhubung ke Materi, Materi memiliki banyak Kuis, dan "
     "setiap Kuis tersusun atas banyak Soal. Relasi Kuis ke Progres bertipe dependensi karena skor kuis "
     "disimpan sebagai bagian dari progres pengguna.", size=10.2)
picture("class-diagram.png", 16.4,
        "Gambar 1. Class diagram Cryptonize Web (PBLIF3-PA04) yang menjadi dasar pemilihan objek.")

# ------------------------------------------------------------------ pemilihan class
heading("2. Pemilihan Dua Class yang Paling Penting", 13, before=12, after=4)
para("Dua class dipilih karena memiliki siklus hidup (lifecycle) paling kaya, aturan transisi yang jelas, "
     "serta dampak langsung terhadap integritas data dan pengalaman pengguna.", size=10.2)
make_table(
    ["Class", "Objek", "Alasan Pemilihan"],
    [
        ["Order", "Order (pesanan beli/jual)",
         "Merupakan inti simulasi trading. Setiap order bergerak melalui status yang jelas: draft, "
         "tervalidasi, terbuka, terisi sebagian, terisi penuh, dibatalkan, ditolak, atau kedaluwarsa. "
         "Transisinya dipengaruhi guard saldo, tipe order (limit/market), kecocokan harga, dan timeout. "
         "Kesalahan pengelolaan state berakibat langsung pada saldo, dana terkunci, dan riwayat transaksi."],
        ["Kuis", "Sesi Kuis (percobaan mengerjakan kuis)",
         "Merupakan inti gamifikasi. Sesi kuis memiliki alur mulai, menjawab, meninjau, mengirim, dinilai, "
         "sampai selesai, serta cabang timer habis dan pembatalan. State menentukan validitas jawaban, "
         "perhitungan skor, perolehan poin, dan posisi pengguna di leaderboard."],
    ],
    [Cm(2.4), Cm(4.4), Cm(9.8)],
)
para("Alasan tidak memilih User atau Materi: kedua class tersebut relatif stabil dan tidak memiliki banyak "
     "transisi keadaan. Sebaliknya, Order dan Sesi Kuis menunjukkan perubahan state yang dipicu event, "
     "guard, dan action sehingga paling tepat dimodelkan dengan Behavioral State Machine.", size=9.8, italic=True)

# ------------------------------------------------------------------ BSM 1
heading("3. Behavioral State Machine 1 — Objek Order", 13, before=10, after=2)
p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2)
r = p.add_run("Nama objek: "); r.bold = True; r.font.size = Pt(10.3)
r = p.add_run("Order (pesanan trading)"); r.font.size = Pt(10.3)
p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2)
r = p.add_run("Nama pembuat: "); r.bold = True; r.font.size = Pt(10.3)
r = p.add_run("Joshua Togar Sibuea (3312501104)"); r.font.size = Pt(10.3)
p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2)
r = p.add_run("Behavioral State Machine 1:"); r.bold = True; r.font.size = Pt(10.3)

picture("sm-order.png", 16.4,
        "Gambar 2. Behavioral State Machine objek Order: dari validasi saldo hingga selesai, batal, atau kedaluwarsa.")

para("State machine Order memisahkan state sebelum order masuk pasar (Draft, Tervalidasi) dari state "
     "setelah order aktif (Terbuka, Sebagian, Terisi, Dibatalkan, Kedaluwarsa). Guard saldo mencegah order "
     "dibuat melebihi dana, sedangkan aksi pada transisi memastikan dana dikunci saat order aktif dan "
     "dilepas kembali ketika order batal atau kedaluwarsa.", size=10.1)
make_table(
    ["No", "Asal", "Event [Guard] / Action", "Tujuan"],
    [
        ["1", "Awal", "buat order", "Draft"],
        ["2", "Draft", "ajukan order [saldo cukup] / kunci dana", "Tervalidasi"],
        ["3", "Draft", "ajukan order [saldo kurang] / tampilkan pesan error", "Ditolak"],
        ["4", "Tervalidasi", "pilih limit / kirim ke order book", "Terbuka"],
        ["5", "Tervalidasi", "pilih market / eksekusi pada harga pasar", "Terisi"],
        ["6", "Terbuka", "harga cocok / kunci aset", "Terisi"],
        ["7", "Terbuka", "match sebagian", "Sebagian"],
        ["8", "Sebagian", "sisa pesanan terpenuhi", "Terisi"],
        ["9", "Terbuka", "batalkan order / lepas dana", "Dibatalkan"],
        ["10", "Terbuka", "timeout / lepas dana", "Kedaluwarsa"],
        ["11", "Terisi", "catat transaksi", "Selesai"],
        ["12", "Ditolak, Dibatalkan, Kedaluwarsa, Selesai", "— (state final)", "Final (●)"],
    ],
    [Cm(1.1), Cm(4.4), Cm(7.9), Cm(3.2)],
)

# ------------------------------------------------------------------ BSM 2
heading("4. Behavioral State Machine 2 — Objek Sesi Kuis", 13, before=10, after=2)
p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2)
r = p.add_run("Nama objek: "); r.bold = True; r.font.size = Pt(10.3)
r = p.add_run("Sesi Kuis (percobaan mengerjakan kuis)"); r.font.size = Pt(10.3)
p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2)
r = p.add_run("Nama pembuat: "); r.bold = True; r.font.size = Pt(10.3)
r = p.add_run("Iwan Gayus Pasaribu (3312501107)"); r.font.size = Pt(10.3)
p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2)
r = p.add_run("Behavioral State Machine 2:"); r.bold = True; r.font.size = Pt(10.3)

picture("sm-kuis.png", 16.4,
        "Gambar 3. Behavioral State Machine objek Sesi Kuis: mulai, menjawab, meninjau, mengirim, dinilai, selesai.")

para("Sesi kuis memiliki dua jalur penyelesaian: jalur normal melalui Meninjau lalu Mengirim, dan jalur "
     "otomatis ketika timer habis. Keduanya bertemu di state Dinilai agar perhitungan skor, penyimpanan "
     "poin, dan pembaruan leaderboard hanya terjadi satu kali. State Dibatalkan menjadi jalur keluar tanpa "
     "menyimpan hasil.", size=10.1)
doc.add_page_break()
make_table(
    ["No", "Asal", "Event [Guard] / Action", "Tujuan"],
    [
        ["1", "Awal", "buka kuis", "Belum Dimulai"],
        ["2", "Belum Dimulai", "mulai kuis / reset jawaban & timer", "Berlangsung"],
        ["3", "Berlangsung", "tinjau jawaban", "Meninjau"],
        ["4", "Meninjau", "kembali mengerjakan", "Berlangsung"],
        ["5", "Meninjau", "kirim jawaban / validasi jawaban", "Mengirim"],
        ["6", "Mengirim", "validasi selesai / hitung skor", "Dinilai"],
        ["7", "Berlangsung", "timer habis / auto-submit", "Kedaluwarsa"],
        ["8", "Kedaluwarsa", "lanjutkan penilaian", "Dinilai"],
        ["9", "Dinilai", "simpan poin / tampilkan hasil", "Selesai"],
        ["10", "Berlangsung", "keluar / konfirmasi", "Dibatalkan"],
        ["11", "Dibatalkan, Selesai", "— (state final)", "Final (●)"],
    ],
    [Cm(1.1), Cm(4.4), Cm(7.9), Cm(3.2)],
)

# ------------------------------------------------------------------ refleksi
heading("5. Refleksi", 13, before=12, after=4)
p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2)
r = p.add_run("1. Apa saja yang Anda pelajari di praktikum ini untuk digunakan di materi selanjutnya?")
r.bold = True; r.font.size = Pt(10.3)
para("Praktikum ini melatih cara membaca lifecycle objek dari class diagram, lalu menerjemahkannya menjadi "
     "state, event, guard, dan action. Kami belajar bahwa state machine bukan sekadar daftar status, tetapi "
     "kontrak perilaku: setiap transisi harus memiliki pemicu dan aksi yang jelas. Kami juga memahami "
     "pentingnya state final dan jalur alternatif (error, pembatalan, timeout) agar sistem tidak terjebak "
     "pada kondisi antara. Pola ini akan dipakai saat merancang sequence diagram, activity diagram, API "
     "backend, pengujian berbasis state transition coverage, dan dokumentasi teknis berikutnya.", size=10.2)
p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2)
r = p.add_run("2. Apa pertanyaan yang masih Anda miliki?")
r.bold = True; r.font.size = Pt(10.3)
para("Kami masih ingin mendalami cara memodelkan state machine paralel (misalnya timer berjalan bersamaan "
     "dengan proses menjawab) memakai orthogonal regions, standar penamaan state dan event yang konsisten "
     "antaranggota tim, serta strategi pengujian untuk memastikan seluruh transisi—termasuk guard dan "
     "timeout—benar-benar teruji. Kami juga ingin mengetahui praktik terbaik menyinkronkan state machine "
     "di front-end dengan state di backend agar tidak terjadi perbedaan status.", size=10.2)

doc.save(OUT)
print("DOCX dibuat:", OUT)
