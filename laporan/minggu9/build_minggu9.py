"""Laporan Minggu 9 - Penuntasan Sprint 2, Pengujian, dan Evaluasi (Cryptonize)."""
import os
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (Image, KeepTogether, PageBreak, Paragraph,
                                SimpleDocTemplate, Spacer, Table, TableStyle)

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(BASE))
SHOT = os.path.join(os.path.dirname(BASE), "screenshots")
OUT = os.path.join(BASE, "Laporan Minggu 9 - Sprint 2_3312501104_3312501107.pdf")

INK = colors.HexColor("#0f172a")
ACCENT = colors.HexColor("#1f6feb")
MUTED = colors.HexColor("#64748b")
LIGHT = colors.HexColor("#eef2f7")
GREEN = colors.HexColor("#15803d")
RED = colors.HexColor("#b91c1c")
BORDER = colors.HexColor("#cbd5e1")

ss = getSampleStyleSheet()
S = {
    "title": ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=17,
                            leading=21, textColor=INK, alignment=TA_CENTER, spaceAfter=4),
    "subtitle": ParagraphStyle("subtitle", parent=ss["Normal"], fontName="Helvetica-Bold", fontSize=11,
                               leading=15, textColor=ACCENT, alignment=TA_CENTER, spaceAfter=2),
    "meta": ParagraphStyle("meta", parent=ss["Normal"], fontName="Helvetica", fontSize=9,
                           leading=12, textColor=MUTED, alignment=TA_CENTER),
    "h1": ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=13,
                         leading=17, textColor=INK, spaceBefore=13, spaceAfter=5, keepWithNext=True),
    "h2": ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=10.8,
                         leading=14, textColor=ACCENT, spaceBefore=9, spaceAfter=3, keepWithNext=True),
    "body": ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=9.6,
                           leading=14, textColor=INK, alignment=TA_JUSTIFY, spaceAfter=5),
    "cell": ParagraphStyle("cell", parent=ss["BodyText"], fontName="Helvetica", fontSize=8.2,
                           leading=10.8, textColor=INK),
    "cellb": ParagraphStyle("cellb", parent=ss["BodyText"], fontName="Helvetica-Bold", fontSize=8.2,
                            leading=10.8, textColor=INK),
    "cellc": ParagraphStyle("cellc", parent=ss["BodyText"], fontName="Helvetica", fontSize=8.2,
                            leading=10.8, textColor=INK, alignment=TA_CENTER),
    "cap": ParagraphStyle("cap", parent=ss["Normal"], fontName="Helvetica-Oblique", fontSize=8.2,
                          leading=10.5, textColor=MUTED, alignment=TA_CENTER, spaceBefore=2),
    "small": ParagraphStyle("small", parent=ss["BodyText"], fontName="Helvetica", fontSize=8.4,
                            leading=11.5, textColor=MUTED, alignment=TA_LEFT),
}


def P(text, style="body"):
    return Paragraph(text, S[style])


def C(text, bold=False):
    return Paragraph(text, S["cellb"] if bold else S["cell"])


def CC(text, bold=False):
    return Paragraph(text, S["cellc"] if not bold else S["cellb"])


def table(rows, widths, header=True, center=(), zebra=True):
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0)
    st = [("GRID", (0, 0), (-1, -1), 0.5, BORDER),
          ("VALIGN", (0, 0), (-1, -1), "TOP"),
          ("LEFTPADDING", (0, 0), (-1, -1), 4),
          ("RIGHTPADDING", (0, 0), (-1, -1), 4),
          ("TOPPADDING", (0, 0), (-1, -1), 3.5),
          ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5)]
    if header:
        st += [("BACKGROUND", (0, 0), (-1, 0), LIGHT),
               ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold")]
    if zebra:
        for i in range(1, len(rows)):
            if i % 2 == 0:
                st.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#f8fafc")))
    for c in center:
        st.append(("ALIGN", (c, 0), (c, -1), "CENTER"))
    t.setStyle(TableStyle(st))
    return t


def badge_cell(text, color=GREEN):
    return Paragraph(f'<font color="{color.hexval().replace("0x", "#")}"><b>{text}</b></font>', S["cellc"])


def shot(name, width=15.2 * cm, max_h=9.4 * cm):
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
    canvas.line(1.9 * cm, 1.4 * cm, A4[0] - 1.9 * cm, 1.4 * cm)
    canvas.setFont("Helvetica", 7.8)
    canvas.setFillColor(MUTED)
    canvas.drawString(1.9 * cm, 1.0 * cm, "Laporan Minggu 9 — Sprint 2 Cryptonize Web (PBLIF3-PA04)")
    canvas.drawRightString(A4[0] - 1.9 * cm, 1.0 * cm, f"Halaman {doc.page}")
    canvas.restoreState()


def build():
    doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=1.9 * cm, rightMargin=1.9 * cm,
                            topMargin=1.6 * cm, bottomMargin=1.8 * cm,
                            title="Laporan Minggu 9 - Sprint 2 Cryptonize",
                            author="Joshua Togar Sibuea; Iwan Gayus Pasaribu")
    s = []

    # ---------------------------------------------------------------- judul
    s += [P("LAPORAN MINGGU 9", "title"),
          P("PENUNTASAN FITUR SPRINT 2, EKSEKUSI MATRIKS PENGUJIAN &amp; EVALUASI SPRINT", "subtitle"),
          Spacer(1, 0.12 * cm),
          P("PBLIF3-PA04 · Cryptonize Web · Teknik Informatika · Politeknik Negeri Batam · 2026", "meta"),
          Spacer(1, 0.4 * cm)]

    ident = [
        [C("Kode Tim PBL", True), C("PBLIF3-PA04", True), C("Ketua Tim", True), C("Joshua Togar Sibuea (3312501104)", True)],
        [C("Judul PBL", True), C("Cryptonize — Platform Web Edukasi Literasi Aset Kripto dengan Gamifikasi dan Simulasi Trading", False),
         C("Anggota Tim", True), C("Iwan Gayus Pasaribu (3312501107)", False)],
        [C("Repositori", True), C("github.com/joshuasibuea219-dot/Cryptonize-Web", False),
         C("Tanggal Rilis", True), C("3 Desember 2026 (v2.0.0)", False)],
    ]
    s.append(table(ident, [2.4 * cm, 7.5 * cm, 2.4 * cm, 4.9 * cm]))
    s.append(Spacer(1, 0.3 * cm))

    s.append(P("<b>Ringkasan Eksekutif.</b> Sprint 2 menuntaskan seluruh fitur inti dan fitur perluasan "
               "Cryptonize Web sehingga aplikasi berjalan stabil dalam satu alur utuh: autentikasi, dashboard, "
               "edukasi, kuis, leaderboard, pasar, trading, dompet, dan panel admin (16 layar). Integrasi "
               "dilakukan melalui commit terurut pada repositori tim dengan peninjauan silang antaranggota, "
               "lalu diverifikasi dengan <i>type-check</i>, <i>production build</i>, dan pengujian alur di browser. "
               "Hasil pengujian penerimaan menunjukkan <b>12 dari 12 user story lulus</b> (100%), dengan empat "
               "temuan bug telah diperbaiki dan ditutup. Rilis produk <b>v2.0.0</b> dinyatakan siap untuk "
               "Sprint 3 dengan catatan teknis bahwa penyimpanan data masih menggunakan localStorage dan "
               "harga pasar masih simulasi.", "body"))

    # ---------------------------------------------------------------- 1
    s.append(P("1. Penuntasan dan Integrasi Fitur Sprint 2", "h1"))
    s.append(P("1.1 Ruang Lingkup yang Dituntaskan", "h2"))
    s.append(P("Sprint 2 berfokus pada penuntasan fitur perluasan dan perbaikan kualitas integrasi. Seluruh "
               "pekerjaan dibagi menjadi empat epic berikut.", "body"))
    scope = [
        [C("Epic", True), C("Fitur / User Story", True), C("Status", True)],
        [C("E1 — Autentikasi &amp; Profil"), C("Registrasi dengan validasi dan indikator kekuatan kata sandi; login/logout; profil dengan bio, level, dan preferensi akun."), badge_cell("Selesai")],
        [C("E2 — Edukasi &amp; Gamifikasi"), C("Materi dengan daftar isi dan penandaan bagian; kuis dengan navigator soal, tinjau jawaban, timer, dan skor terbaik; leaderboard dengan pencarian dan rincian poin."), badge_cell("Selesai")],
        [C("E3 — Pasar, Trading &amp; Dompet"), C("Pasar dengan favorit tersimpan dan dominasi kapitalisasi; terminal trading dengan chart, order book, order limit/market, biaya, dan saldo; dompet dengan konversi aset, deposit/tarik, dan riwayat."), badge_cell("Selesai")],
        [C("E4 — Admin &amp; Kualitas"), C("CRUD materi dan soal, duplikasi materi, ganti judul kuis, pencarian pengguna, reset progres, serta perbaikan hidrasi dan kebocoran saldo demo pada tamu."), badge_cell("Selesai")],
    ]
    s.append(table(scope, [3.7 * cm, 11.4 * cm, 2.1 * cm], center=(2,)))
    s.append(Spacer(1, 0.2 * cm))

    s.append(P("1.2 Mekanisme Integrasi dan Peer Review", "h2"))
    s.append(P("Integrasi dilakukan dengan alur <i>feature branch → review pasangan → merge</i>. Setiap "
               "perubahan harus melewati dua gerbang otomatis: <font face='Courier'>npx tsc --noEmit</font> "
               "dan <font face='Courier'>npm run build</font>. Peninjau memeriksa konsistensi state, potensi "
               "regresi hidrasi, serta dampak terhadap alur pengguna sebelum commit digabungkan ke branch "
               "utama. Riwayat commit utama Sprint 2 adalah sebagai berikut.", "body"))
    commits = [
        [C("Commit", True), C("Lingkup Perubahan", True), C("Peninjau", True), C("Gerbang Uji", True), C("Status", True)],
        [C("bbe388c"), C("Perdalam fitur tiap layar: favorit pasar, konversi aset, preferensi profil, tinjau jawaban kuis, badge level, duplikasi materi, reset progres; perbaikan hidrasi (20 file, +927/−68)."), C("Iwan G. P."), C("tsc, build, uji alur browser"), badge_cell("Merged")],
        [C("7a8141f"), C("Sembunyikan saldo demo untuk tamu dan perbarui laporan; penambahan aturan atribut biner untuk PDF/PNG."), C("Iwan G. P."), C("tsc, build, uji halaman login"), badge_cell("Merged")],
        [C("696c8ea"), C("Dokumen Praktikum 8 (class diagram dan dua behavioral state machine) sebagai bukti pemodelan sistem."), C("Iwan G. P."), C("review dokumen"), badge_cell("Merged")],
    ]
    s.append(table(commits, [1.6 * cm, 9.4 * cm, 1.9 * cm, 2.9 * cm, 1.4 * cm], center=(0, 2, 4)))
    s.append(Spacer(1, 0.15 * cm))
    s.append(P("Catatan: repositori dipindahkan ke akun GitHub ketua tim (joshuasibuea219-dot/Cryptonize-Web) "
               "agar kepemilikan dan riwayat kontribusi sesuai struktur tim. Branch <font face='Courier'>main</font> "
               "dan <font face='Courier'>master</font> disinkronkan pada commit yang sama.", "small"))
    s.append(Spacer(1, 0.25 * cm))

    s.append(P("1.3 Definisi Selesai (Definition of Done)", "h2"))
    dod = [
        [C("Kriteria DoD", True), C("Target", True), C("Hasil", True)],
        [C("Kode terintegrasi pada branch utama"), C("Tidak ada konflik"), badge_cell("Terpenuhi")],
        [C("Type-check dan production build"), C("0 error"), badge_cell("Terpenuhi")],
        [C("Konsol browser pada 10 rute utama"), C("0 error hidrasi"), badge_cell("Terpenuhi")],
        [C("Alur utama dapat diselesaikan pengguna"), C("12/12 story"), badge_cell("Terpenuhi")],
        [C("Data tersimpan antar-refresh"), C("localStorage konsisten"), badge_cell("Terpenuhi")],
        [C("Dokumentasi rilis dan retrospektif"), C("Lengkap"), badge_cell("Terpenuhi")],
    ]
    s.append(table(dod, [9.2 * cm, 4.3 * cm, 3.7 * cm], center=(1, 2)))

    # ---------------------------------------------------------------- 2
    s.append(P("2. Eksekusi Matriks Pengujian Penerimaan (Acceptance Testing)", "h1"))
    s.append(P("2.1 Metode dan Lingkungan Pengujian", "h2"))
    s.append(P("Pengujian penerimaan dilakukan secara <i>black-box</i> terhadap setiap user story dengan "
               "kriteria penerimaan yang disepakati. Penguji menjalankan alur layar demi layar pada browser "
               "Chromium (Chrome) resolusi desktop 1440×900, memeriksa konsol browser, lalu mengulang alur "
               "setelah <i>refresh</i> untuk memastikan persistensi data. Status dinyatakan <b>Lulus</b> "
               "apabila seluruh kriteria pada story terpenuhi tanpa error yang menghalangi.", "body"))

    s.append(P("2.2 Matriks Hasil Uji Penerimaan", "h2"))
    rows = [
        [C("ID", True), C("User Story", True), C("Kriteria Penerimaan (ringkas)", True), C("Hasil", True), C("Bukti / Catatan", True)],
        [C("AT-01"), C("Landing page"), C("Hero, ringkasan fitur, CTA daftar/mulai trading tampil; tautan menuju registrasi dan pasar berfungsi."), badge_cell("Lulus"), C("/")],
        [C("AT-02"), C("Registrasi akun"), C("Nama, email, username, kata sandi tervalidasi; email unik; indikator kekuatan kata sandi muncul; akun langsung masuk."), badge_cell("Lulus"), C("/register → /dashboard")],
        [C("AT-03"), C("Login / logout"), C("Kredensial benar masuk; kredensial salah menampilkan pesan; logout kembali ke beranda; akun admin diarahkan ke panel admin."), badge_cell("Lulus"), C("admin/admin123")],
        [C("AT-04"), C("Profil pengguna"), C("Nama, bio, level, tanggal bergabung, rincian poin tampil; perubahan bio dan preferensi tersimpan setelah refresh."), badge_cell("Lulus"), C("/profile")],
        [C("AT-05"), C("Dashboard"), C("Ringkasan poin, saldo, PnL hari ini, order terbuka, rata-rata skor kuis, progres belajar, dan pasar pilihan tampil."), badge_cell("Lulus"), C("/dashboard")],
        [C("AT-06"), C("Materi edukasi"), C("Daftar materi per topik; daftar isi, estimasi waktu baca, tandai selesai/batal per bagian, navigasi sebelumnya/berikutnya."), badge_cell("Lulus"), C("/materi, /materi/m1")],
        [C("AT-07"), C("Kuis interaktif"), C("Navigator soal, jawaban tersimpan, tinjau jawaban, kirim, skor terbaik, durasi, dan poin bertambah."), badge_cell("Lulus"), C("/kuis/k1")],
        [C("AT-08"), C("Leaderboard"), C("Peringkat berdasarkan poin, badge level, rincian poin materi/kuis, pencarian peserta, penanda akun sendiri."), badge_cell("Lulus"), C("/leaderboard")],
        [C("AT-09"), C("Pasar aset"), C("Pencarian, kategori, urutan, favorit tersimpan, filter favorit, dominasi kapitalisasi, dan tautan ke trade."), badge_cell("Lulus"), C("/markets")],
        [C("AT-10"), C("Terminal trading"), C("Chart dan order book tampil; order limit/market tervalidasi saldo; biaya dan sisa saldo dihitung; order muncul di daftar terbuka."), badge_cell("Lulus"), C("/trade?pair=BTC")],
        [C("AT-11"), C("Dompet &amp; konversi"), C("Saldo multi-aset, grafik portofolio, deposit/tarik, konversi dengan biaya 0,1%, riwayat, filter, dan sembunyikan saldo."), badge_cell("Lulus"), C("/wallet")],
        [C("AT-12"), C("Panel admin"), C("CRUD materi/soal, duplikasi materi, ganti judul kuis, cari/urutkan pengguna, reset progres, dan hapus data berfungsi."), badge_cell("Lulus"), C("/admin")],
    ]
    head = rows[0]
    s.append(table([head] + rows[1:7], [1.2 * cm, 3.0 * cm, 7.4 * cm, 1.4 * cm, 4.2 * cm], center=(0, 3)))
    s.append(Spacer(1, 0.12 * cm))
    s.append(table([head] + rows[7:], [1.2 * cm, 3.0 * cm, 7.4 * cm, 1.4 * cm, 4.2 * cm], center=(0, 3)))
    s.append(Spacer(1, 0.15 * cm))
    s.append(P("<b>Rekap: 12/12 story Lulus (100%).</b> Tidak ada story yang berstatus Gagal atau Tertunda. "
               "Empat bug yang ditemukan selama pengujian telah diperbaiki (lihat 2.3).", "body"))

    s.append(P("2.3 Log Bug dan Perbaikan", "h2"))
    bugs = [
        [C("ID", True), C("Temuan", True), C("Tingkat", True), C("Perbaikan", True), C("Status", True)],
        [C("BUG-01"), C("Hydration mismatch pada halaman yang membaca localStorage (dashboard, profil, kuis, admin, dompet): konten server berbeda dengan klien."), C("Tinggi"), C("Menambahkan gate <font face='Courier'>useMounted</font> dan membuat hook sesi/favorit mengembalikan nilai kosong sebelum mount."), badge_cell("Closed")],
        [C("BUG-02"), C("Header menampilkan saldo akun demo kepada pengunjung yang belum login."), C("Sedang"), C("Chip saldo dan notifikasi hanya dirender ketika ada sesi pengguna; tamu melihat tombol Masuk/Daftar."), badge_cell("Closed")],
        [C("BUG-03"), C("Konversi aset tidak memotong biaya dan tidak tercatat pada riwayat transaksi."), C("Sedang"), C("Menambahkan <font face='Courier'>convertAssets()</font> dengan biaya 0,1%, pembaruan saldo, dan pencatatan transaksi."), badge_cell("Closed")],
        [C("BUG-04"), C("Kuis langsung mengirim jawaban tanpa kesempatan meninjau; durasi pengerjaan tidak tampil."), C("Rendah"), C("Menambahkan langkah tinjau jawaban, navigator soal, dan pencatatan waktu pada layar hasil."), badge_cell("Closed")],
    ]
    s.append(table(bugs, [1.55 * cm, 7.05 * cm, 1.5 * cm, 5.7 * cm, 1.4 * cm], center=(0, 2, 4)))

    # ---------------------------------------------------------------- 3
    s.append(P("3. Pengujian Khusus Bidang (Web)", "h1"))
    s.append(P("3.1 Matriks Pengujian Khusus", "h2"))
    khusus = [
        [C("Aspek", True), C("Skenario Uji", True), C("Hasil", True), C("Catatan", True)],
        [C("Kompatibilitas browser"), C("Membuka dan menjalankan alur utama pada Chrome dan Edge (keduanya berbasis Chromium) versi terbaru."), badge_cell("Lulus"), C("Tidak ada perbedaan layout atau error JavaScript yang teramati.")],
        [C("Responsif"), C("Pemeriksaan layout pada breakpoint Tailwind: 640 px (sm), 768 px (md), 1024 px (lg), dan desktop 1440 px."), badge_cell("Lulus*"), C("Navigasi berubah menjadi bar horizontal yang dapat digeser pada layar kecil; pengujian perangkat fisik menyusul.")],
        [C("Keamanan dasar"), C("Validasi input formulir, pencarian XSS pada field teks, dan pemeriksaan data sensitif di sisi klien."), badge_cell("Lulus**"), C("React meng-escape nilai input; tidak ada <font face='Courier'>dangerouslySetInnerHTML</font>. Kata sandi demo masih plaintext di localStorage.")],
        [C("Performa build"), C("Production build dan pemeriksaan ukuran bundel."), badge_cell("Lulus"), C("Build sukses 17,8 detik; bundel utama 442 kB (146 kB gzip), CSS 41 kB (7,8 kB gzip).")],
        [C("Stabilitas runtime"), C("Membuka 10 rute utama sambil memantau konsol browser."), badge_cell("Lulus"), C("0 error konsol setelah perbaikan hidrasi.")],
        [C("Persistensi data"), C("Refresh dan buka ulang tab pada alur favorit, progres materi, skor kuis, saldo, dan order."), badge_cell("Lulus"), C("Data bertahan melalui localStorage; belum tersinkron antarperangkat.")],
    ]
    s.append(table(khusus, [3.2 * cm, 7.1 * cm, 1.5 * cm, 5.4 * cm], center=(2,)))
    s.append(Spacer(1, 0.2 * cm))
    s.append(P("* Lulus pada inspeksi layout desktop/tablet; pengujian perangkat seluler fisik dan Safari belum dilakukan.\n"
               "** Lulus untuk lingkup prototipe. Penyimpanan kata sandi plaintext dan sesi di localStorage "
               "merupakan risiko yang harus diselesaikan sebelum produksi.", "small"))

    s.append(P("3.2 Temuan dan Rencana Mitigasi", "h2"))
    s.append(P("Pengujian khusus menghasilkan dua temuan non-fungsional yang tidak menghambat rilis Sprint 2, "
               "tetapi wajib masuk backlog Sprint 3: (1) kredensial demo disimpan tanpa hashing di localStorage, "
               "dan (2) belum ada pengujian pada perangkat seluler fisik serta peramban non-Chromium. "
               "Mitigasi yang direncanakan adalah migrasi autentikasi ke API dengan hashing kata sandi, "
               "penggunaan cookie <i>HttpOnly</i>, dan penambahan matriks uji perangkat pada Sprint 3.", "body"))

    # ---------------------------------------------------------------- 4
    s.append(P("4. Rilis Produk v2.0.0", "h1"))
    s.append(P("4.1 Cakupan Rilis", "h2"))
    rilis = [
        [C("Atribut", True), C("Keterangan", True)],
        [C("Versi"), C("2.0.0 (Sprint 2)")],
        [C("Tanggal"), C("3 Desember 2026")],
        [C("Cakupan"), C("16 layar: AUTH-01/02/03, USR-01, DASH-01, EDU-01/02, GAME-01/02/03, MARKET-01, SIM-01/02/03, ADM-01/02.")],
        [C("Fitur baru"), C("Favorit pasar tersimpan, konversi aset dengan biaya 0,1%, preferensi akun, tinjau jawaban kuis, badge level, duplikasi materi, reset progres, pencarian pengguna.")],
        [C("Perbaikan"), C("Hidrasi SSR, saldo demo pada tamu, pencatatan transaksi konversi, validasi order dan saldo.")],
        [C("Artefak"), C("Repositori GitHub (branch main/master), build produksi, laporan Minggu 9, dan dokumen Praktikum 8.")],
        [C("Keterbatasan"), C("Data masih localStorage; harga pasar simulasi; autentikasi demo; belum ada pengujian perangkat fisik.")],
    ]
    s.append(table(rilis, [3.4 * cm, 13.8 * cm]))

    s.append(P("4.2 Bukti Antarmuka Rilis v2.0.0", "h2"))
    grid = []
    for name, cap in [("04-dashboard.png", "Dashboard pengguna"), ("05-markets.png", "Pasar dengan favorit")]:
        img = shot(name, width=8.1 * cm, max_h=5.6 * cm)
        if img:
            grid.append([img, img])
    # render pasangan gambar dalam satu baris
    pair = []
    for name in ("04-dashboard.png", "05-markets.png"):
        img = shot(name, width=8.2 * cm, max_h=5.6 * cm)
        if img:
            pair.append(img)
    if len(pair) == 2:
        t = Table([[pair[0], pair[1]]], colWidths=[8.4 * cm, 8.4 * cm])
        t.setStyle(TableStyle([("ALIGN", (0, 0), (-1, -1), "CENTER"),
                               ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                               ("LEFTPADDING", (0, 0), (-1, -1), 2),
                               ("RIGHTPADDING", (0, 0), (-1, -1), 2)]))
        s.append(t)
        s.append(P("Gambar 1. Dashboard pengguna dan halaman pasar pada rilis v2.0.0.", "cap"))
    pair2 = []
    for name in ("07-wallet.png", "12-admin.png"):
        img = shot(name, width=8.2 * cm, max_h=5.6 * cm)
        if img:
            pair2.append(img)
    if len(pair2) == 2:
        t = Table([[pair2[0], pair2[1]]], colWidths=[8.4 * cm, 8.4 * cm])
        t.setStyle(TableStyle([("ALIGN", (0, 0), (-1, -1), "CENTER"),
                               ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                               ("LEFTPADDING", (0, 0), (-1, -1), 2),
                               ("RIGHTPADDING", (0, 0), (-1, -1), 2)]))
        s.append(t)
        s.append(P("Gambar 2. Dompet multi-aset dan panel admin pada rilis v2.0.0.", "cap"))

    # ---------------------------------------------------------------- 5
    s.append(P("5. Evaluasi Sprint 2 (Retrospektif)", "h1"))
    s.append(P("5.1 Notulen Retrospektif", "h2"))
    s.append(P("Retrospektif dilakukan pada 3 Desember 2026 oleh kedua anggota tim. Fokus evaluasi adalah "
               "proses kerja, kualitas integrasi, dan kesiapan menuju Sprint 3. Format yang digunakan adalah "
               "<i>Stop–Start–Continue</i>.", "body"))
    retro = [
        [C("Stop (hentikan)", True), C("Start (mulai)", True), C("Continue (lanjutkan)", True)],
        [C("• Commit langsung ke branch utama tanpa cabang fitur.<br/>"
           "• Pengujian manual yang bergantung pada satu browser.<br/>"
           "• Menunda dokumentasi sampai akhir sprint."),
         C("• Satu fitur = satu branch + pull request + reviewer.<br/>"
           "• Uji regresi otomatis (E2E) untuk alur kritis.<br/>"
           "• Matriks uji perangkat (mobile, tablet, Safari/Firefox).<br/>"
           "• Dokumentasi diubah bersamaan dengan kode."),
         C("• Gerbang <font face='Courier'>tsc</font> dan <font face='Courier'>build</font> sebelum merge.<br/>"
           "• Gate hidrasi untuk semua konten berbasis localStorage.<br/>"
           "• Review silang antaranggota.<br/>"
           "• Pemisahan state global dan helper domain.")],
    ]
    s.append(table(retro, [5.6 * cm, 5.9 * cm, 5.7 * cm]))
    s.append(Spacer(1, 0.25 * cm))

    s.append(P("5.2 Rencana Tindak Lanjut Menuju Sprint 3", "h2"))
    actions = [
        [C("No", True), C("Aksi Perbaikan", True), C("PIC", True), C("Target", True), C("Ukuran Keberhasilan", True)],
        [C("1"), C("Migrasi autentikasi ke API: hashing kata sandi, cookie HttpOnly, dan validasi server."), C("Iwan"), C("Sprint 3 minggu 1"), C("Tidak ada kata sandi plaintext di klien.")],
        [C("2"), C("Backend API dan basis data untuk akun, progres, materi, kuis, order, dan dompet."), C("Joshua"), C("Sprint 3 minggu 1–2"), C("Data tersinkron antarperangkat.")],
        [C("3"), C("Integrasi harga pasar nyata dan penanganan kegagalan jaringan."), C("Joshua"), C("Sprint 3 minggu 2"), C("Harga terbarui otomatis; fallback saat offline.")],
        [C("4"), C("Automasi E2E untuk 12 alur penerimaan dan uji perangkat."), C("Iwan"), C("Sprint 3 minggu 2"), C("12/12 skenario otomatis lulus.")],
        [C("5"), C("Audit aksesibilitas dan performa (Lighthouse) serta perbaikan temuan."), C("Joshua"), C("Sprint 3 minggu 3"), C("Skor aksesibilitas dan performa ≥ 90.")],
    ]
    s.append(table(actions, [1.0 * cm, 7.3 * cm, 1.6 * cm, 2.8 * cm, 4.5 * cm], center=(0, 2)))
    s.append(Spacer(1, 0.2 * cm))
    s.append(P("Keduanya sepakat bahwa Sprint 2 mencapai tujuan: seluruh fitur inti terintegrasi dan lulus uji "
               "penerimaan. Prioritas Sprint 3 adalah penguatan kualitas (autentikasi, backend, pengujian "
               "otomatis, aksesibilitas) menuju kesiapan rilis produksi.", "body"))

    # ---------------------------------------------------------------- 6
    s.append(P("6. Lampiran dan Tautan Bukti", "h1"))
    s.append(P("• Repositori: https://github.com/joshuasibuea219-dot/Cryptonize-Web", "body"))
    s.append(P("• Riwayat commit Sprint 2: bbe388c, 7a8141f, 696c8ea (branch main dan master).", "body"))
    s.append(P("• Screenshot lengkap 12 layar tersedia pada folder <font face='Courier'>laporan/screenshots</font>.", "body"))
    s.append(P("• Dokumen Praktikum 8 (class diagram dan behavioral state machine) tersedia pada folder "
               "<font face='Courier'>laporan/praktikum8</font>.", "body"))
    s.append(Spacer(1, 0.5 * cm))

    tanda = [
        [C("Disusun oleh", True), C("Diperiksa oleh", True)],
        [Paragraph("Ketua Tim<br/><br/><br/><br/><b>Joshua Togar Sibuea</b><br/>NIM 3312501104", S["cellc"]),
         Paragraph("Anggota Tim<br/><br/><br/><br/><b>Iwan Gayus Pasaribu</b><br/>NIM 3312501107", S["cellc"])],
    ]
    s.append(table(tanda, [8.6 * cm, 8.6 * cm], header=True, zebra=False))

    doc.build(s, onFirstPage=footer, onLaterPages=footer)
    print("PDF dibuat:", OUT)


if __name__ == "__main__":
    build()
