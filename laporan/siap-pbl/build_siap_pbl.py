"""Laporan progres aplikasi + isi Kanban SIAP PBL (Cryptonize)."""
import os
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (Image, KeepTogether, Paragraph, SimpleDocTemplate,
                                Spacer, Table, TableStyle)

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "Laporan Progres & Kanban SIAP PBL_3312501104_3312501107.pdf")

INK = colors.HexColor("#0f172a")
ACCENT = colors.HexColor("#1f6feb")
MUTED = colors.HexColor("#64748b")
LIGHT = colors.HexColor("#eef2f7")
GREEN = colors.HexColor("#15803d")
AMBER = colors.HexColor("#b45309")
BORDER = colors.HexColor("#cbd5e1")

ss = getSampleStyleSheet()
S = {
    "title": ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=16.5,
                            leading=20, textColor=INK, alignment=TA_CENTER, spaceAfter=4),
    "sub": ParagraphStyle("sub", parent=ss["Normal"], fontName="Helvetica-Bold", fontSize=10.5,
                          leading=14, textColor=ACCENT, alignment=TA_CENTER, spaceAfter=2),
    "meta": ParagraphStyle("meta", parent=ss["Normal"], fontName="Helvetica", fontSize=8.8,
                           leading=11, textColor=MUTED, alignment=TA_CENTER),
    "h1": ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=12.5,
                         leading=16, textColor=INK, spaceBefore=11, spaceAfter=4, keepWithNext=True),
    "h2": ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=10.2,
                         leading=13, textColor=ACCENT, spaceBefore=7, spaceAfter=3, keepWithNext=True),
    "body": ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.3,
                           leading=13.2, textColor=INK, alignment=TA_JUSTIFY, spaceAfter=4),
    "cell": ParagraphStyle("cell", parent=ss["BodyText"], fontName="Helvetica", fontSize=7.9,
                           leading=10.2, textColor=INK),
    "cellb": ParagraphStyle("cellb", parent=ss["BodyText"], fontName="Helvetica-Bold", fontSize=7.9,
                            leading=10.2, textColor=INK),
    "cellc": ParagraphStyle("cellc", parent=ss["BodyText"], fontName="Helvetica", fontSize=7.9,
                            leading=10.2, textColor=INK, alignment=TA_CENTER),
    "small": ParagraphStyle("small", parent=ss["BodyText"], fontName="Helvetica", fontSize=8,
                            leading=10.8, textColor=MUTED, alignment=TA_LEFT),
}


def P(t, s="body"):
    return Paragraph(t, S[s])


def C(t, b=False):
    return Paragraph(t, S["cellb"] if b else S["cell"])


def CC(t, b=False):
    return Paragraph(t, S["cellb"] if b else S["cellc"])


def ok(t="Lulus"):
    return Paragraph(f'<font color="#15803d"><b>{t}</b></font>', S["cellc"])


def warn(t="Proses"):
    return Paragraph(f'<font color="#b45309"><b>{t}</b></font>', S["cellc"])


def table(rows, widths, center=(), zebra=True):
    t = Table(rows, colWidths=widths, repeatRows=1)
    st = [("GRID", (0, 0), (-1, -1), 0.5, BORDER),
          ("VALIGN", (0, 0), (-1, -1), "TOP"),
          ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
          ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
          ("TOPPADDING", (0, 0), (-1, -1), 3),
          ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
          ("BACKGROUND", (0, 0), (-1, 0), LIGHT)]
    if zebra:
        for i in range(1, len(rows)):
            if i % 2 == 0:
                st.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#f8fafc")))
    for c in center:
        st.append(("ALIGN", (c, 0), (c, -1), "CENTER"))
    t.setStyle(TableStyle(st))
    return t


SHOT = os.path.join(os.path.dirname(BASE), "screenshots")


def shot(name, width=8.1 * cm, max_h=5.6 * cm):
    path = os.path.join(SHOT, name)
    if not os.path.exists(path):
        return None
    from PIL import Image as PILImage
    with PILImage.open(path) as im:
        w, h = im.size
    height = width * h / w
    if height > max_h:
        height = max_h
        width = height * w / h
    img = Image(path, width=width, height=height)
    img.hAlign = "CENTER"
    return img


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(BORDER)
    canvas.setLineWidth(0.5)
    canvas.line(1.7 * cm, 1.35 * cm, A4[0] - 1.7 * cm, 1.35 * cm)
    canvas.setFont("Helvetica", 7.6)
    canvas.setFillColor(MUTED)
    canvas.drawString(1.7 * cm, 0.95 * cm, "Laporan Progres & Kanban SIAP PBL — Cryptonize (PBLIF3-PA04)")
    canvas.drawRightString(A4[0] - 1.7 * cm, 0.95 * cm, f"Halaman {doc.page}")
    canvas.restoreState()


def build():
    doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=1.7 * cm, rightMargin=1.7 * cm,
                            topMargin=1.5 * cm, bottomMargin=1.7 * cm,
                            title="Laporan Progres & Kanban SIAP PBL - Cryptonize",
                            author="Joshua Togar Sibuea; Iwan Gayus Pasaribu")
    s = []

    s += [P("LAPORAN PROGRES APLIKASI &amp; KANBAN SIAP PBL", "title"),
          P("CRYPTONIZE — PLATFORM EDUKASI LITERASI ASET KRIPTO &amp; SIMULASI TRADING", "sub"),
          P("PBLIF3-PA04 · Teknik Informatika · Politeknik Negeri Batam · 2026", "meta"),
          Spacer(1, 0.3 * cm)]

    ident = [
        [C("Nama Proyek", True), C("Cryptonize Web"), C("Kode Tim", True), C("PBLIF3-PA04")],
        [C("Ketua", True), C("Joshua Togar Sibuea (3312501104)"), C("Anggota", True), C("Iwan Gayus Pasaribu (3312501107)")],
        [C("Repositori Git", True), C("https://github.com/joshuasibuea219-dot/Cryptonize-Web"), C("Branch", True), C("main / master")],
    ]
    s.append(table(ident, [2.5 * cm, 7.2 * cm, 2.3 * cm, 5.6 * cm]))
    s.append(Spacer(1, 0.25 * cm))

    s.append(P("<b>Status:</b> Dalam pengembangan — Sprint 2 selesai, bersiap masuk Sprint 3. Seluruh "
               "lapisan antarmuka dan alur bisnis sisi klien telah berfungsi dalam satu alur utuh dengan data "
               "tersimpan di browser. Backend API dan basis data masih dalam pengerjaan.", "body"))

    s.append(P("1. Progres Aplikasi", "h1"))
    prog = [
        [C("Aspek", True), C("Capaian", True), C("Keterangan", True)],
        [C("Layar / UI"), C("100%"), C("16 dari 16 layar mockup selesai dan saling terhubung.")],
        [C("Fitur fungsional"), C("95%"), C("Autentikasi, dashboard, materi, kuis, leaderboard, pasar, trading, dompet, profil, admin berfungsi.")],
        [C("State &amp; data"), C("95%"), C("Sesi, progres, poin, favorit, order, saldo, dan riwayat tersimpan di localStorage.")],
        [C("Backend &amp; basis data"), C("15%"), C("Kontrak data dan struktur fungsi disiapkan; API server belum dibuat.")],
        [C("Pengujian"), C("85%"), C("12/12 uji penerimaan lulus; otomasi E2E dan uji perangkat menyusul.")],
        [C("Dokumentasi"), C("100%"), C("README, laporan P10, Praktikum 8, laporan Minggu 9, dan Kanban tersedia.")],
        [C("PROGRES KESELURUHAN", True), C("90%", True), C("Front-end siap demo; tahap berikutnya integrasi backend dan deployment produksi.")],
    ]
    s.append(table(prog, [4.3 * cm, 2.0 * cm, 11.3 * cm], center=(1,)))

    s.append(P("2. Fitur yang Sudah Berfungsi", "h1"))
    fitur = [
        [C("Modul / Layar", True), C("Fitur yang Berfungsi", True), C("Status", True)],
        [C("AUTH-01 Landing"), C("Hero, ringkasan fitur, preview pasar, CTA daftar dan mulai trading."), ok("Berfungsi")],
        [C("AUTH-02 Registrasi"), C("Validasi nama/email/username, email unik, indikator kekuatan kata sandi, auto-login."), ok("Berfungsi")],
        [C("AUTH-03 Login/Logout"), C("Login username/email, pesan error, logout, akun demo admin (admin/admin123)."), ok("Berfungsi")],
        [C("USR-01 Profil"), C("Bio, level, tanggal bergabung, rincian poin, preferensi (sembunyikan saldo, 2FA demo, notifikasi)."), ok("Berfungsi")],
        [C("DASH-01 Dashboard"), C("Poin, saldo, PnL hari ini, order terbuka, rata-rata skor kuis, progres belajar, pasar pilihan."), ok("Berfungsi")],
        [C("EDU-01/02 Materi"), C("Daftar materi per topik, daftar isi, estimasi waktu baca, tandai selesai per bagian, navigasi prev/next."), ok("Berfungsi")],
        [C("GAME-01/02 Kuis"), C("Navigator soal, simpan jawaban, tinjau jawaban, kirim, skor terbaik, durasi, perolehan poin."), ok("Berfungsi")],
        [C("GAME-03 Leaderboard"), C("Peringkat poin, badge level, rincian poin materi vs kuis, pencarian peserta, penanda akun sendiri."), ok("Berfungsi")],
        [C("MARKET-01 Pasar"), C("Pencarian, kategori, urutan, sparkline, favorit tersimpan, filter favorit, dominasi kapitalisasi."), ok("Berfungsi")],
        [C("SIM-01/02 Trade"), C("Chart candlestick, order book, order limit/market, validasi saldo, biaya, sisa saldo, order terbuka."), ok("Berfungsi")],
        [C("SIM-03 Dompet"), C("Saldo multi-aset, grafik portofolio, deposit/tarik simulasi, konversi aset (biaya 0,1%), riwayat, filter."), ok("Berfungsi")],
        [C("ADM-01/02 Admin"), C("CRUD materi dan soal, duplikasi materi, ganti judul kuis, cari/urutkan pengguna, reset progres."), ok("Berfungsi")],
    ]
    s.append(table(fitur, [3.4 * cm, 12.4 * cm, 1.9 * cm], center=(2,)))

    s.append(P("3. Hasil Uji Fungsionalitas", "h1"))
    s.append(P("Pengujian black-box dijalankan pada Chrome/Edge desktop, termasuk refresh untuk memastikan "
               "persistensi data. Hasil ringkasnya:", "body"))
    uji = [
        [C("ID", True), C("Skenario Uji", True), C("Hasil", True), C("Bukti", True)],
        [C("AT-01"), C("Landing page tampil dan CTA menuju registrasi/pasar."), ok(), C("/")],
        [C("AT-02"), C("Registrasi valid, email unik, akun langsung masuk."), ok(), C("/register")],
        [C("AT-03"), C("Login benar/salah, logout, akun admin masuk panel admin."), ok(), C("/login")],
        [C("AT-04"), C("Profil tampil; bio dan preferensi tersimpan setelah refresh."), ok(), C("/profile")],
        [C("AT-05"), C("Dashboard menampilkan poin, saldo, PnL, order, skor, progres."), ok(), C("/dashboard")],
        [C("AT-06"), C("Materi terbuka; tandai selesai/batal dan navigasi berfungsi."), ok(), C("/materi/m1")],
        [C("AT-07"), C("Kuis: jawab, tinjau, kirim, skor dan durasi muncul."), ok(), C("/kuis/k1")],
        [C("AT-08"), C("Leaderboard: peringkat, badge, rincian poin, pencarian."), ok(), C("/leaderboard")],
        [C("AT-09"), C("Pasar: cari/filter, favorit bertahan setelah refresh."), ok(), C("/markets")],
        [C("AT-10"), C("Trade: order limit/market tervalidasi, biaya dan saldo benar."), ok(), C("/trade?pair=BTC")],
        [C("AT-11"), C("Dompet: deposit/tarik, konversi 0,1%, riwayat, sembunyikan saldo."), ok(), C("/wallet")],
        [C("AT-12"), C("Admin: CRUD materi/soal, duplikasi, rename, cari user, reset."), ok(), C("/admin")],
    ]
    s.append(table(uji, [1.2 * cm, 9.9 * cm, 1.4 * cm, 5.2 * cm], center=(0, 2)))
    s.append(Spacer(1, 0.12 * cm))
    s.append(P("<b>Rekap: 12/12 skenario Lulus (100%).</b> Tidak ada skenario Gagal. Empat bug ditemukan dan "
               "sudah ditutup: hidrasi SSR, saldo demo pada tamu, biaya/riwayat konversi, dan langkah tinjau kuis. "
               "Uji non-fungsional: kompatibilitas Chrome/Edge lulus, 0 error konsol pada 10 rute utama, "
               "build produksi sukses (bundel utama 146 kB gzip).", "body"))

    s.append(P("4. Kanban SIAP PBL", "h1"))
    s.append(P("Kolom mengikuti papan Kanban SIAP PBL. Kartu yang sudah selesai ditempatkan pada kolom "
               "<b>Selesai</b>; pekerjaan Sprint 3 ditempatkan pada kolom berikutnya. ID kartu dapat langsung "
               "digunakan saat mengisi papan.", "body"))

    kanban = [
        [C("SELESAI (Done)", True), C("REVIEW / TESTING", True), C("SEDANG DIKERJAKAN", True), C("BELUM DIMULAI / BACKLOG", True)],
        [
            Paragraph(
                "<b>K-01</b> Landing page<br/>"
                "<b>K-02</b> Registrasi + kekuatan sandi<br/>"
                "<b>K-03</b> Login/logout + admin demo<br/>"
                "<b>K-04</b> Profil &amp; preferensi<br/>"
                "<b>K-05</b> Dashboard<br/>"
                "<b>K-06</b> Materi + progres<br/>"
                "<b>K-07</b> Kuis + tinjau jawaban<br/>"
                "<b>K-08</b> Leaderboard<br/>"
                "<b>K-09</b> Pasar + favorit<br/>"
                "<b>K-10</b> Trade + order book<br/>"
                "<b>K-11</b> Dompet + konversi<br/>"
                "<b>K-12</b> Panel admin<br/>"
                "<b>K-13</b> Perbaikan hidrasi &amp; build", S["cell"]),
            Paragraph(
                "<b>K-14</b> Regresi 12 alur penerimaan<br/>"
                "<b>K-15</b> Audit aksesibilitas (Lighthouse)<br/>"
                "<b>K-16</b> Uji perangkat mobile/tablet<br/>"
                "<b>K-17</b> Uji keamanan sesi &amp; input<br/>"
                "<i>PIC: Iwan &amp; Joshua</i>", S["cell"]),
            Paragraph(
                "<b>K-18</b> API autentikasi (hashing, HttpOnly)<br/>"
                "<b>K-19</b> Skema basis data &amp; migrasi<br/>"
                "<b>K-20</b> API progres, kuis, order, dompet<br/>"
                "<b>K-21</b> Integrasi harga pasar nyata<br/>"
                "<i>PIC: Joshua (API), Iwan (auth)</i>", S["cell"]),
            Paragraph(
                "<b>K-22</b> Deployment produksi + domain<br/>"
                "<b>K-23</b> Automasi E2E (Playwright)<br/>"
                "<b>K-24</b> 2FA dan verifikasi email<br/>"
                "<b>K-25</b> KYC &amp; deposit Rupiah<br/>"
                "<b>K-26</b> Monitoring dan logging<br/>"
                "<i>Target: Sprint 3–4</i>", S["cell"]),
        ],
    ]
    s.append(table(kanban, [4.35 * cm, 4.1 * cm, 4.15 * cm, 4.3 * cm], center=(0,)))
    s.append(Spacer(1, 0.18 * cm))
    s.append(P("Aturan status: <b>Selesai</b> = fitur berfungsi dan lolos uji penerimaan; <b>Review/Testing</b> = "
               "sudah dikerjakan, menunggu verifikasi; <b>Sedang Dikerjakan</b> = Sprint 3 aktif; "
               "<b>Belum Dimulai/Backlog</b> = belum masuk sprint aktif.", "small"))

    s.append(P("5. Isian Form SIAP PBL (siap tempel)", "h1"))
    isian = [
        [C("Field", True), C("Isian", True)],
        [C("Nama Proyek"), C("Cryptonize Web — Platform Edukasi Literasi Aset Kripto dengan Gamifikasi dan Simulasi Trading")],
        [C("Kode / Nama Tim"), C("PBLIF3-PA04")],
        [C("Ketua / Anggota"), C("Joshua Togar Sibuea (3312501104) / Iwan Gayus Pasaribu (3312501107)")],
        [C("Progres"), C("90% — 16/16 layar selesai; 12/12 uji penerimaan lulus; backend API 15%")],
        [C("Status"), C("Dalam Pengembangan (Sprint 2 selesai, Sprint 3 berjalan)")],
        [C("Tautan Git"), C("https://github.com/joshuasibuea219-dot/Cryptonize-Web")],
        [C("Branch"), C("main (sinkron dengan master)")],
        [C("Deskripsi Singkat"), C("Aplikasi web edukasi kripto dan simulasi trading tanpa risiko: materi, kuis, leaderboard, pasar, order limit/market, dompet multi-aset, serta panel admin. Data saat ini tersimpan di localStorage dan harga masih simulasi.")],
        [C("Fitur Utama"), C("Autentikasi &amp; profil; dashboard; materi &amp; progres; kuis &amp; tinjau jawaban; leaderboard; pasar &amp; favorit; trading &amp; order book; dompet &amp; konversi; panel admin.")],
        [C("Hasil Uji"), C("12/12 skenario fungsional Lulus (100%); 4 bug diperbaiki; 0 error konsol pada 10 rute utama; build &amp; type-check lulus.")],
        [C("Kendala"), C("Backend/API dan basis data belum ada; harga simulasi; autentikasi demo; uji perangkat fisik belum dilakukan.")],
        [C("Rencana Berikutnya"), C("API autentikasi &amp; data, integrasi harga nyata, uji otomatis E2E, audit aksesibilitas, deployment produksi.")],
    ]
    s.append(table(isian, [3.5 * cm, 14.2 * cm]))

    s.append(P("6. Tautan Repositori Git", "h1"))
    s.append(P("• URL: <b>https://github.com/joshuasibuea219-dot/Cryptonize-Web</b>", "body"))
    s.append(P("• Branch aktif: <b>main</b> dan <b>master</b> (commit terakhir: 3405d91).", "body"))
    s.append(P("• Struktur: <font face='Courier'>src/routes</font> (16 layar), <font face='Courier'>src/lib</font> "
               "(state &amp; logika), <font face='Courier'>src/components</font> (UI), "
               "<font face='Courier'>src/data</font> (data simulasi), <font face='Courier'>laporan</font> "
               "(dokumen P10, Praktikum 8, Minggu 9).", "body"))
    s.append(Spacer(1, 0.2 * cm))

    s.append(P("7. Bukti Antarmuka", "h1"))
    pair = []
    for name in ("04-dashboard.png", "12-admin.png"):
        img = shot(name, width=8.1 * cm, max_h=5.4 * cm)
        if img:
            pair.append(img)
    if len(pair) == 2:
        t = Table([[pair[0], pair[1]]], colWidths=[8.5 * cm, 8.5 * cm])
        t.setStyle(TableStyle([("ALIGN", (0, 0), (-1, -1), "CENTER"),
                               ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                               ("LEFTPADDING", (0, 0), (-1, -1), 2),
                               ("RIGHTPADDING", (0, 0), (-1, -1), 2)]))
        s.append(t)
        s.append(P("Gambar 1. Dashboard pengguna dan panel admin pada rilis v2.0.0.", "small"))
    s.append(Spacer(1, 0.3 * cm))

    tanda = [[Paragraph("<b>Disusun oleh</b><br/><br/><br/>Joshua Togar Sibuea<br/>NIM 3312501104", S["cellc"]),
              Paragraph("<b>Diperiksa oleh</b><br/><br/><br/>Iwan Gayus Pasaribu<br/>NIM 3312501107", S["cellc"])]]
    t = Table(tanda, colWidths=[8.85 * cm, 8.85 * cm])
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.5, BORDER),
                           ("TOPPADDING", (0, 0), (-1, -1), 7),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
    s.append(t)

    doc.build(s, onFirstPage=footer, onLaterPages=footer)
    print("PDF dibuat:", OUT)


if __name__ == "__main__":
    build()
