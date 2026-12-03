"""Berkas Checkpoint Sprint 2 (Minggu 10) - Cryptonize, tim PBL-IF3PA11."""
import os
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (Image, Paragraph, SimpleDocTemplate, Spacer,
                                Table, TableStyle)

BASE = os.path.dirname(os.path.abspath(__file__))
SHOT = os.path.join(os.path.dirname(BASE), "screenshots")
OUT = os.path.join(BASE, "Checkpoint Sprint 2_3312501104_3312501107.pdf")

INK = colors.HexColor("#111111")
GRAY = colors.HexColor("#555555")
LIGHT = colors.HexColor("#e5e7eb")
SOFT = colors.HexColor("#f3f4f6")
BORDER = colors.HexColor("#9ca3af")

ss = getSampleStyleSheet()
S = {
    "title": ParagraphStyle("title", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=15.5,
                            leading=18, textColor=INK, alignment=TA_CENTER, spaceAfter=2),
    "sub": ParagraphStyle("sub", parent=ss["Normal"], fontName="Helvetica-Bold", fontSize=9.6,
                          leading=12, textColor=INK, alignment=TA_CENTER, spaceAfter=1),
    "meta": ParagraphStyle("meta", parent=ss["Normal"], fontName="Helvetica", fontSize=7.8,
                           leading=10, textColor=GRAY, alignment=TA_CENTER),
    "h1": ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=10.8,
                         leading=13, textColor=INK, spaceBefore=7, spaceAfter=3, keepWithNext=True),
    "body": ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica", fontSize=8.2,
                           leading=11.2, textColor=INK, alignment=TA_JUSTIFY, spaceAfter=3),
    "cell": ParagraphStyle("cell", parent=ss["BodyText"], fontName="Helvetica", fontSize=7.1,
                           leading=9.2, textColor=INK),
    "cellb": ParagraphStyle("cellb", parent=ss["BodyText"], fontName="Helvetica-Bold", fontSize=7.1,
                            leading=9.2, textColor=INK),
    "cellc": ParagraphStyle("cellc", parent=ss["BodyText"], fontName="Helvetica", fontSize=7.1,
                            leading=9.2, textColor=INK, alignment=TA_CENTER),
    "small": ParagraphStyle("small", parent=ss["BodyText"], fontName="Helvetica", fontSize=6.8,
                            leading=9, textColor=GRAY, alignment=TA_LEFT),
}


def P(t, s="body"):
    return Paragraph(t, S[s])


def C(t, b=False):
    return Paragraph(t, S["cellb"] if b else S["cell"])


def CC(t, b=False):
    return Paragraph(t, S["cellb"] if b else S["cellc"])


def table(rows, widths, center=(), header=True, zebra=False):
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0)
    st = [("GRID", (0, 0), (-1, -1), 0.4, BORDER),
          ("VALIGN", (0, 0), (-1, -1), "TOP"),
          ("LEFTPADDING", (0, 0), (-1, -1), 3),
          ("RIGHTPADDING", (0, 0), (-1, -1), 3),
          ("TOPPADDING", (0, 0), (-1, -1), 2.4),
          ("BOTTOMPADDING", (0, 0), (-1, -1), 2.4)]
    if header:
        st += [("BACKGROUND", (0, 0), (-1, 0), LIGHT),
               ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold")]
    if zebra:
        for i in range(1, len(rows)):
            if i % 2 == 0:
                st.append(("BACKGROUND", (0, i), (-1, i), SOFT))
    for c in center:
        st.append(("ALIGN", (c, 0), (c, -1), "CENTER"))
    t.setStyle(TableStyle(st))
    return t


def shot(name, width, max_h):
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
    canvas.setLineWidth(0.4)
    canvas.line(1.6 * cm, 1.15 * cm, A4[0] - 1.6 * cm, 1.15 * cm)
    canvas.setFont("Helvetica", 6.8)
    canvas.setFillColor(GRAY)
    canvas.drawString(1.6 * cm, 0.8 * cm, "Checkpoint Sprint 2 — Cryptonize — PBL-IF3PA11")
    canvas.drawRightString(A4[0] - 1.6 * cm, 0.8 * cm, f"Hal. {doc.page}")
    canvas.restoreState()


def build():
    doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=1.6 * cm, rightMargin=1.6 * cm,
                            topMargin=1.3 * cm, bottomMargin=1.4 * cm,
                            title="Berkas Checkpoint Sprint 2 - Cryptonize",
                            author="Joshua Togar Sibuea; Iwan Gayus Pasaribu")
    s = []

    # ------------------------------------------------------------------ header
    s += [P("BERKAS CHECKPOINT SPRINT 2", "title"),
          P("Sprint 2 Review, Retrospektif &amp; Perencanaan Penguatan Kualitas (Sprint 3)", "sub"),
          P("Cryptonize Web — Platform Edukasi Literasi Aset Kripto dengan Gamifikasi dan Simulasi Trading", "meta"),
          Spacer(1, 0.16 * cm)]

    ident = [
        [C("Nama Tim", True), C("PBL-IF3PA11", True), C("Ketua Tim", True), C("Joshua Togar Sibuea (3312501104)")],
        [C("Mata Kuliah", True), C("Proyek Berbasis Pembelajaran (PBL)"), C("Anggota Tim", True), C("Iwan Gayus Pasaribu (3312501107)")],
        [C("Rilis", True), C("v2.0.0 — 3 Desember 2026"), C("Repositori", True), C("github.com/joshuasibuea219-dot/Cryptonize-Web")],
    ]
    s.append(table(ident, [2.25 * cm, 6.0 * cm, 2.25 * cm, 7.3 * cm]))
    s.append(Spacer(1, 0.14 * cm))
    s.append(P("Rilis v2.0.0 memuat 16 layar yang saling terhubung dalam satu alur aplikasi: autentikasi, profil, "
               "dashboard, materi, kuis, leaderboard, pasar, trading, dompet, dan panel admin. Seluruh fitur inti "
               "Sprint 2 telah diuji penerimaan dan dinyatakan lulus. Berkas ini merangkum hasil review, status "
               "papan, notulen retrospektif, rotasi peran, serta rencana Sprint 3.", "body"))

    # ------------------------------------------------------------------ 1 review
    s.append(P("1. Sprint 2 Review — Live Demo", "h1"))
    demo = [
        [C("No", True), C("Skenario Demo", True), C("Hasil", True), C("Catatan Umpan Balik", True)],
        [C("1"), C("Registrasi akun baru, validasi, dan kekuatan kata sandi; login/logout serta akun admin."), C("Lulus"), C("Alur masuk jelas; pesan kesalahan informatif."),],
        [C("2"), C("Dashboard: poin, saldo, PnL hari ini, order terbuka, skor kuis, dan progres belajar."), C("Lulus"), C("Informasi utama terlihat dalam satu layar."),],
        [C("3"), C("Materi: daftar isi, tandai bagian selesai, navigasi materi; kuis: jawab, tinjau, kirim, skor."), C("Lulus"), C("Progres dan poin langsung memperbarui leaderboard."),],
        [C("4"), C("Pasar: pencarian, filter, favorit; trade: order limit/market, biaya, sisa saldo."), C("Lulus"), C("Validasi saldo mencegah order melebihi dana."),],
        [C("5"), C("Dompet: deposit/tarik, konversi aset 0,1%, riwayat, sembunyikan saldo."), C("Lulus"), C("Saldo dan riwayat konsisten setelah refresh."),],
        [C("6"), C("Admin: tambah/ubah/hapus materi dan soal, duplikasi, ganti judul, cari pengguna, reset progres."), C("Lulus"), C("Perubahan langsung tampil di sisi pengguna."),],
    ]
    s.append(table(demo, [0.8 * cm, 8.9 * cm, 1.3 * cm, 6.0 * cm], center=(0, 2)))

    imgs = []
    for name in ("04-dashboard.png", "05-markets.png"):
        img = shot(name, width=7.9 * cm, max_h=4.7 * cm)
        if img:
            imgs.append(img)
    if len(imgs) == 2:
        t = Table([[imgs[0], imgs[1]]], colWidths=[8.3 * cm, 8.3 * cm])
        t.setStyle(TableStyle([("ALIGN", (0, 0), (-1, -1), "CENTER"),
                               ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                               ("LEFTPADDING", (0, 0), (-1, -1), 2),
                               ("RIGHTPADDING", (0, 0), (-1, -1), 2),
                               ("TOPPADDING", (0, 0), (-1, -1), 2),
                               ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
        s.append(t)
        s.append(P("Tangkapan layar status akhir rilis v2.0.0: dashboard pengguna dan halaman pasar.", "small"))

    # ------------------------------------------------------------------ 2 acceptance
    s.append(P("2. Bukti Hasil Uji Penerimaan v2.0", "h1"))
    uji = [
        [C("ID", True), C("User Story / Skenario", True), C("Hasil", True), C("ID", True), C("User Story / Skenario", True), C("Hasil", True)],
        [C("AT-01"), C("Landing page &amp; navigasi"), C("Lulus"), C("AT-07"), C("Kuis: jawab, tinjau, kirim, skor"), C("Lulus")],
        [C("AT-02"), C("Registrasi &amp; validasi akun"), C("Lulus"), C("AT-08"), C("Leaderboard &amp; pencarian"), C("Lulus")],
        [C("AT-03"), C("Login, logout, akun admin"), C("Lulus"), C("AT-09"), C("Pasar, filter, favorit"), C("Lulus")],
        [C("AT-04"), C("Profil, bio, preferensi"), C("Lulus"), C("AT-10"), C("Trade limit/market &amp; biaya"), C("Lulus")],
        [C("AT-05"), C("Dashboard &amp; ringkasan akun"), C("Lulus"), C("AT-11"), C("Dompet, deposit, konversi"), C("Lulus")],
        [C("AT-06"), C("Materi &amp; progres bagian"), C("Lulus"), C("AT-12"), C("Admin: CRUD, duplikasi, reset"), C("Lulus")],
    ]
    s.append(table(uji, [1.1 * cm, 5.1 * cm, 1.2 * cm, 1.1 * cm, 5.1 * cm, 1.2 * cm], center=(0, 2, 3, 5)))
    s.append(Spacer(1, 0.1 * cm))
    s.append(P("<b>Rekap: 12/12 skenario lulus (100%), 0 gagal.</b> Empat bug ditemukan dan sudah ditutup: "
               "hidrasi SSR pada konten localStorage, saldo demo tampil pada tamu, biaya/riwayat konversi belum "
               "tercatat, dan langkah tinjau kuis belum ada. Uji tambahan: Chrome/Edge lulus, 0 error konsol pada "
               "10 rute utama, build produksi sukses (bundel utama 146 kB gzip).", "body"))

    # ------------------------------------------------------------------ 3 board
    s.append(P("3. Status Papan Siap PBL dan Carry Over", "h1"))
    board = [
        [C("DONE — Sprint 2", True), C("CARRY OVER — Sprint 3", True), C("SEDANG DIKERJAKAN", True), C("BACKLOG", True)],
        [
            Paragraph(
                "K-01 Landing page<br/>K-02 Registrasi<br/>K-03 Login/logout<br/>K-04 Profil<br/>"
                "K-05 Dashboard<br/>K-06 Materi<br/>K-07 Kuis<br/>K-08 Leaderboard<br/>"
                "K-09 Pasar<br/>K-10 Trade<br/>K-11 Dompet<br/>K-12 Admin<br/>K-13 Perbaikan hidrasi", S["cell"]),
            Paragraph(
                "K-14 Regresi 12 alur (otomasi)<br/>K-15 Audit aksesibilitas<br/>"
                "K-16 Uji perangkat mobile/tablet<br/>K-17 Uji keamanan sesi &amp; input<br/>"
                "<b>Alasan:</b> belum masuk Definition of Done Sprint 2.", S["cell"]),
            Paragraph(
                "K-18 API autentikasi<br/>K-19 Skema basis data<br/>"
                "K-20 API progres/kuis/order/dompet<br/>K-21 Integrasi harga pasar nyata<br/>"
                "<b>WIP: 1 kartu aktif per siswa.</b>", S["cell"]),
            Paragraph(
                "K-22 Deployment produksi<br/>K-23 Automasi E2E<br/>"
                "K-24 2FA &amp; verifikasi email<br/>K-25 KYC &amp; deposit Rupiah<br/>"
                "K-26 Monitoring dan logging", S["cell"]),
        ],
    ]
    s.append(table(board, [4.35 * cm, 4.35 * cm, 4.35 * cm, 4.35 * cm], center=(0,)))
    s.append(Spacer(1, 0.08 * cm))
    s.append(P("Papan diperbarui: seluruh kartu Sprint 2 yang lulus uji dipindahkan ke kolom Done; kartu yang "
               "belum tuntas di-carry over secara eksplisit ke Sprint 3. Batas WIP maksimal satu kartu aktif per "
               "siswa dipatuhi, sehingga hanya empat kartu penguatan kualitas yang berjalan bersamaan.", "small"))

    # ------------------------------------------------------------------ page 3
    s.append(Spacer(1, 0.12 * cm))
    s.append(P("4. Notulen Sprint Retrospective", "h1"))
    retro = [
        [C("Stop (hentikan)", True), C("Start (mulai)", True), C("Continue (lanjutkan)", True)],
        [Paragraph(
            "• Commit langsung ke branch utama tanpa cabang fitur.<br/>"
            "• Pengujian manual yang bergantung pada satu browser.<br/>"
            "• Dokumentasi ditunda sampai akhir sprint.<br/>"
            "• Kartu melebihi batas WIP.", S["cell"]),
         Paragraph(
            "• Satu fitur = satu branch + pull request + reviewer.<br/>"
            "• Uji regresi otomatis untuk 12 alur kritis.<br/>"
            "• Matriks uji perangkat (mobile, tablet, peramban lain).<br/>"
            "• Dokumentasi diperbarui bersama kode.<br/>"
            "• Peninjauan kartu di papan setiap awal pekan.", S["cell"]),
         Paragraph(
            "• Gerbang type-check dan build sebelum merge.<br/>"
            "• Gate hidrasi untuk konten berbasis localStorage.<br/>"
            "• Review silang antarangggota.<br/>"
            "• Pemisahan state global dan helper domain.<br/>"
            "• Demo akhir sprint di hadapan dosen.", S["cell"])],
    ]
    s.append(table(retro, [5.6 * cm, 5.9 * cm, 5.6 * cm]))
    s.append(Spacer(1, 0.12 * cm))

    s.append(P("5. Rencana Action Item Sprint 3 dan Rotasi Peran", "h1"))
    actions = [
        [C("No", True), C("Action Item", True), C("PIC", True), C("Target", True), C("Ukuran Keberhasilan", True)],
        [C("1"), C("API autentikasi: hashing kata sandi, cookie HttpOnly, validasi server."), C("Iwan (SM)"), C("Minggu 1"), C("Tidak ada kata sandi plaintext di klien.")],
        [C("2"), C("Skema basis data dan API progres, kuis, order, serta dompet."), C("Joshua (PO)"), C("Minggu 1–2"), C("Data tersinkron antarperangkat.")],
        [C("3"), C("Integrasi harga pasar nyata dan penanganan kegagalan jaringan."), C("Joshua (PO)"), C("Minggu 2"), C("Harga terbarui otomatis dengan fallback.")],
        [C("4"), C("Automasi E2E 12 alur penerimaan dan uji perangkat."), C("Iwan (SM)"), C("Minggu 2"), C("12/12 skenario otomatis lulus.")],
        [C("5"), C("Audit aksesibilitas dan performa, lalu perbaiki temuan."), C("Joshua (PO)"), C("Minggu 3"), C("Skor aksesibilitas dan performa ≥ 90.")],
    ]
    s.append(table(actions, [0.8 * cm, 8.0 * cm, 2.1 * cm, 1.7 * cm, 4.5 * cm], center=(0, 2, 3)))
    s.append(Spacer(1, 0.1 * cm))
    s.append(P("<b>Rotasi peran tahap akhir:</b> Joshua Togar Sibuea menjadi <b>Product Owner (PO)</b> yang "
               "menjaga prioritas kualitas dan integrasi API; Iwan Gayus Pasaribu menjadi <b>Scrum Master (SM)</b> "
               "yang menjaga proses, papan, pengujian, dan penghilang hambatan. Rotasi ini menggantikan pembagian "
               "peran teknis Sprint 2 (Joshua: front-end/trading, Iwan: autentikasi/materi/pengujian).", "body"))

    # ------------------------------------------------------------------ 6 git
    s.append(P("6. Git Tag dan Tautan Repositori", "h1"))
    s.append(P("• Tag rilis: <b>v2.0.0</b> (annotated tag pada branch main).", "body"))
    s.append(P("• Repositori: <b>github.com/joshuasibuea219-dot/Cryptonize-Web</b>", "body"))
    s.append(P("• Tautan tag: <b>github.com/joshuasibuea219-dot/Cryptonize-Web/releases/tag/v2.0.0</b>", "body"))
    s.append(P("• Isi tag: seluruh kode rilis v2.0.0, 16 layar, pengujian penerimaan, dan dokumen checkpoint ini.", "body"))
    s.append(Spacer(1, 0.25 * cm))

    tanda = [[Paragraph("<b>Disusun oleh</b><br/><br/>Joshua Togar Sibuea<br/>NIM 3312501104", S["cellc"]),
              Paragraph("<b>Diperiksa oleh</b><br/><br/>Iwan Gayus Pasaribu<br/>NIM 3312501107", S["cellc"])]]
    t = Table(tanda, colWidths=[8.9 * cm, 8.9 * cm])
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.4, BORDER),
                           ("TOPPADDING", (0, 0), (-1, -1), 5),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    s.append(t)

    doc.build(s, onFirstPage=footer, onLaterPages=footer)
    print("PDF dibuat:", OUT)


if __name__ == "__main__":
    build()
