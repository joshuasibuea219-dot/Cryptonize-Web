"""Membuat diagram SVG untuk Praktikum 8 (class diagram + 2 state machine)."""
import os
from html import escape

BASE = os.path.dirname(os.path.abspath(__file__))
FONT = "Segoe UI, Arial, sans-serif"
ACCENT = "#1f6feb"
INK = "#0f172a"
MUTED = "#475569"

def svg_open(w, h):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" font-family="{FONT}">',
            '<defs>'
            '<marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M 0 0 L 10 5 L 0 10 z" fill="{INK}"/></marker>'
            '<filter id="shadow" x="-10%" y="-10%" width="120%" height="130%">'
            '<feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#0f172a" flood-opacity="0.10"/></filter>'
            '</defs>',
            f'<rect width="{w}" height="{h}" fill="#ffffff"/>']

def text(x, y, s, size=13, weight="normal", fill=INK, anchor="start", italic=False):
    style = f' font-style="italic"' if italic else ""
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}"{style}>{escape(s)}</text>')

def label(x, y, s, size=12, anchor="middle", fill=INK):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="600" paint-order="stroke" stroke="#ffffff" stroke-width="6" '
            f'stroke-linejoin="round">{escape(s)}</text>')

def line(x1, y1, x2, y2, dashed=False, arrow=False, color=INK, width=1.6):
    d = ' stroke-dasharray="7 5"' if dashed else ""
    m = ' marker-end="url(#arrow)"' if arrow else ""
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"'
            f'{d}{m} />')

def poly(points, dashed=False, arrow=True, color=INK, width=1.6):
    pts = " ".join(f"{x},{y}" for x, y in points)
    d = ' stroke-dasharray="7 5"' if dashed else ""
    m = ' marker-end="url(#arrow)"' if arrow else ""
    return (f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"'
            f'{d}{m} stroke-linejoin="round" />')

def assoc_label(x, y, s):
    return label(x, y, s, size=11.5)


# ---------------------------------------------------------------- class diagram
def class_box(x, y, w, name, attrs, methods):
    lh, head = 19, 34
    h = head + 9 + len(attrs) * lh + 8 + len(methods) * lh + 9
    g = [f'<g filter="url(#shadow)">',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#ffffff" stroke="#94a3b8" stroke-width="1.2"/>',
         f'<path d="M {x} {y+6} Q {x} {y} {x+6} {y} L {x+w-6} {y} Q {x+w} {y} {x+w} {y+6} L {x+w} {y+head} L {x} {y+head} Z" fill="{ACCENT}"/>',
         text(x + w/2, y + 23, name, 15.5, "700", "#ffffff", "middle"),
         '</g>']
    yy = y + head + 9 + 14
    for a in attrs:
        g.append(text(x + 12, yy, a, 12.4))
        yy += lh
    yy += 2
    g.append(f'<line x1="{x}" y1="{yy-6}" x2="{x+w}" y2="{yy-6}" stroke="#cbd5e1" stroke-width="1"/>')
    yy += 14
    for m in methods:
        g.append(text(x + 12, yy, m, 12.4, fill="#0b4aa2"))
        yy += lh
    return g, h

def make_class_diagram():
    W, H = 1600, 1050
    s = svg_open(W, H)
    s.append(text(40, 28, "CLASS DIAGRAM — CRYPTONIZE WEB (PBLIF3-PA04)", 18, "700", INK))
    s.append(text(40, 50, "Entitas inti: pengguna, akun trading, pasar, order, transaksi, progres belajar, materi, kuis, dan soal.",
                  11.5, "normal", MUTED))

    boxes = {
        "User": dict(x=50, y=80, w=340,
                     attrs=["- id: string", "- nama: string", "- email: string", "- username: string",
                            "- role: UserRole", "- preferensi: Preferensi"],
                     methods=["+ login(): Session", "+ updateProfile(): void", "+ logout(): void"]),
        "Akun": dict(x=630, y=80, w=340,
                     attrs=["- userId: string", "- balances: Map<Aset, number>", "- transactions: Transaksi[]"],
                     methods=["+ deposit(nominal): void", "+ withdraw(nominal): void", "+ convert(dari, ke): void"]),
        "Transaksi": dict(x=1210, y=80, w=340,
                          attrs=["- id: string", "- kind: Kind", "- symbol: string", "- amount: number",
                                 "- valueUsdt: number", "- status: Status"],
                          methods=["+ catat(): void"]),
        "Progres": dict(x=50, y=430, w=340,
                        attrs=["- userId: string", "- materiId: string", "- bagianSelesai: number[]",
                               "- skorKuis: Map<string, number>"],
                        methods=["+ tandaiBagian(): void", "+ simpanSkor(): void", "+ reset(): void"]),
        "Order": dict(x=630, y=430, w=340,
                      attrs=["- id: string", "- symbol: string", "- side: Side", "- type: OrderType",
                             "- price: number", "- amount: number", "- status: OrderStatus"],
                      methods=["+ validasi(): boolean", "+ cocokkan(): void", "+ batalkan(): void", "+ selesai(): void"]),
        "Pasar": dict(x=1210, y=430, w=340,
                      attrs=["- symbol: string", "- nama: string", "- harga: number", "- change24h: number",
                             "- marketCap: number"],
                      methods=["+ hargaTerakhir(): number", "+ perbaruiHarga(): void"]),
        "Materi": dict(x=50, y=800, w=340,
                       attrs=["- id: string", "- judul: string", "- topik: Topik", "- ringkasan: string",
                              "- sections: Section[]"],
                       methods=["+ hitungWaktuBaca(): number", "+ tandaiSelesai(): void", "+ navigasi(): Materi"]),
        "Kuis": dict(x=630, y=800, w=340,
                     attrs=["- id: string", "- judul: string", "- materiId: string", "- soal: Soal[]",
                            "- durasiDetik: number"],
                     methods=["+ mulai(): SesiKuis", "+ jawab(soalId, pilihan): void", "+ tinjau(): void", "+ nilai(): number"]),
        "Soal": dict(x=1210, y=800, w=340,
                     attrs=["- id: string", "- pertanyaan: string", "- pilihan: string[]", "- jawabanBenar: number"],
                     methods=["+ cekJawaban(pilihan): boolean"]),
    }
    heights = {}
    for name, b in boxes.items():
        g, h = class_box(b["x"], b["y"], b["w"], name, b["attrs"], b["methods"])
        s += g
        heights[name] = h

    def mid_y(n):
        return boxes[n]["y"] + heights[n] / 2

    s.append(line(390, mid_y("User"), 630, mid_y("Akun")))
    s.append(assoc_label(400, mid_y("User") - 8, "1"))
    s.append(assoc_label(605, mid_y("Akun") - 8, "1"))

    s.append(line(220, boxes["User"]["y"] + heights["User"], 220, boxes["Progres"]["y"]))
    s.append(assoc_label(230, boxes["User"]["y"] + heights["User"] + 22, "1"))
    s.append(assoc_label(230, boxes["Progres"]["y"] - 8, "1"))

    s.append(line(800, boxes["Akun"]["y"] + heights["Akun"], 800, boxes["Order"]["y"]))
    s.append(assoc_label(810, boxes["Akun"]["y"] + heights["Akun"] + 22, "1"))
    s.append(assoc_label(810, boxes["Order"]["y"] - 8, "0..*"))

    s.append(line(970, mid_y("Akun"), 1210, mid_y("Transaksi")))
    s.append(assoc_label(985, mid_y("Akun") - 8, "1"))
    s.append(assoc_label(1190, mid_y("Transaksi") - 8, "0..*"))

    s.append(line(220, boxes["Progres"]["y"] + heights["Progres"], 220, boxes["Materi"]["y"]))
    s.append(assoc_label(230, boxes["Progres"]["y"] + heights["Progres"] + 22, "1"))
    s.append(assoc_label(230, boxes["Materi"]["y"] - 8, "1"))

    s.append(line(390, mid_y("Materi"), 630, mid_y("Kuis")))
    s.append(assoc_label(405, mid_y("Materi") - 8, "1"))
    s.append(assoc_label(605, mid_y("Kuis") - 8, "0..*"))

    s.append(line(970, mid_y("Kuis"), 1210, mid_y("Soal")))
    s.append(assoc_label(985, mid_y("Kuis") - 8, "1"))
    s.append(assoc_label(1190, mid_y("Soal") - 8, "2..*"))

    s.append(line(970, mid_y("Order"), 1210, mid_y("Pasar"), dashed=True, arrow=True))
    s.append(label(1090, mid_y("Order") - 9, "membaca harga acuan", 11))

    s.append(poly([(630, 860), (520, 860), (520, 600), (390, 600)], dashed=True, arrow=True))
    s.append(label(525, 720, "menyimpan skor", 11, "start"))

    s.append(text(40, H - 18, "Keterangan: garis penuh = asosiasi/komposisi; garis putus-putus = dependensi. Multiplisitas ditulis di kedua ujung relasi.",
                  10.5, "normal", MUTED))
    s.append("</svg>")
    return "\n".join(s)


# ---------------------------------------------------------------- state machine
def state_box(x, y, w, h, title, sub=None):
    g = [f'<g filter="url(#shadow)">',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#eef4ff" stroke="{ACCENT}" stroke-width="2"/>',
         text(x + w/2, y + (31 if sub else h/2 + 6), title, 15.5, "700", INK, "middle")]
    if sub:
        g.append(text(x + w/2, y + 53, sub, 11, "normal", MUTED, "middle"))
    g.append('</g>')
    return g

def start_dot(x, y):
    return [f'<circle cx="{x}" cy="{y}" r="10" fill="{INK}"/>']

def final_state(x, y, r=21):
    return [f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="2"/>',
            f'<circle cx="{x}" cy="{y}" r="{r-6}" fill="{INK}"/>']


def make_sm_order():
    W, H = 1480, 800
    s = svg_open(W, H)
    s.append(text(40, 32, "BEHAVIORAL STATE MACHINE 1 — OBJEK: ORDER", 18, "700", INK))
    s.append(text(40, 54, "Siklus hidup pesanan beli/jual mulai dari validasi saldo sampai selesai, batal, atau kedaluwarsa.",
                  11.5, "normal", MUTED))

    s += start_dot(70, 400)
    s += state_box(140, 350, 210, 90, "Draft", "entry / isi formulir order")
    s += state_box(430, 350, 210, 90, "Tervalidasi", "do / cek saldo & biaya")
    s += state_box(750, 210, 200, 90, "Terbuka", "do / tunggu harga cocok")
    s += state_box(1060, 210, 200, 90, "Terisi", "do / kunci aset")
    s += state_box(750, 440, 200, 90, "Sebagian", "do / match sebagian")
    s += state_box(430, 80, 210, 90, "Kedaluwarsa", "entry / lepas dana")
    s += state_box(430, 600, 210, 90, "Ditolak", "entry / tampilkan error")
    s += state_box(750, 600, 200, 90, "Dibatalkan", "entry / lepas dana")
    s += state_box(1060, 600, 200, 90, "Selesai", "entry / catat transaksi")

    s.append(line(80, 400, 140, 400, arrow=True))

    s.append(line(350, 395, 430, 395, arrow=True))
    s.append(label(390, 378, "[saldo cukup]", 10.5))
    s.append(label(390, 416, "/ kunci dana", 10.5))

    s.append(poly([(245, 440), (245, 560), (535, 560), (535, 600)], arrow=True))
    s.append(label(300, 545, "[saldo kurang]", 10.5, "start"))
    s.append(label(300, 582, "/ tolak order", 10.5, "start"))

    s.append(poly([(640, 380), (700, 380), (700, 255), (750, 255)], arrow=True))
    s.append(label(724, 244, "[limit]", 10.5))

    s.append(poly([(640, 355), (665, 355), (665, 175), (1160, 175), (1160, 210)], arrow=True))
    s.append(label(900, 163, "[market] / eksekusi harga pasar", 10.5))

    s.append(line(950, 255, 1060, 255, arrow=True))
    s.append(label(1005, 240, "[harga cocok]", 10.5))

    s.append(line(850, 300, 850, 440, arrow=True))
    s.append(label(862, 372, "[match sebagian]", 10.5, "start"))

    s.append(poly([(950, 485), (1130, 485), (1130, 300)], arrow=True))
    s.append(label(1080, 470, "[sisa terpenuhi]", 10.5))

    s.append(poly([(850, 210), (850, 125), (640, 125)], arrow=True))
    s.append(label(740, 113, "[timeout] / lepas dana", 10.5))

    s.append(poly([(800, 300), (800, 410), (725, 410), (725, 645), (750, 645)], arrow=True))
    s.append(label(738, 560, "[batal] / lepas dana", 10.5, "start"))

    s.append(line(1160, 300, 1160, 600, arrow=True))
    s.append(label(1175, 455, "/ catat transaksi", 10.5, "start"))

    s.append(line(1260, 645, 1300, 645, arrow=True))
    s += final_state(1340, 645, 18)

    s += final_state(535, 725, 18)
    s.append(line(535, 690, 535, 705, arrow=True))
    s += final_state(850, 725, 18)
    s.append(line(850, 690, 850, 705, arrow=True))
    s += final_state(380, 125, 18)
    s.append(line(430, 125, 400, 125, arrow=True))

    s.append("</svg>")
    return "\n".join(s)


def make_sm_kuis():
    W, H = 1480, 800
    s = svg_open(W, H)
    s.append(text(40, 32, "BEHAVIORAL STATE MACHINE 2 — OBJEK: SESI KUIS", 18, "700", INK))
    s.append(text(40, 54, "Siklus hidup pengerjaan kuis: mulai, menjawab, meninjau, mengirim, dinilai, lalu selesai.",
                  11.5, "normal", MUTED))

    s += start_dot(70, 390)
    s += state_box(140, 345, 220, 90, "Belum Dimulai", "entry / reset jawaban")
    s += state_box(470, 345, 220, 90, "Berlangsung", "do / jawab soal & timer")
    s += state_box(780, 210, 200, 90, "Meninjau", "do / cek jawaban")
    s += state_box(1080, 210, 200, 90, "Mengirim", "do / validasi jawaban")
    s += state_box(1080, 440, 200, 90, "Dinilai", "do / hitung skor & poin")
    s += state_box(470, 80, 220, 90, "Kedaluwarsa", "entry / auto-submit")
    s += state_box(470, 600, 220, 90, "Dibatalkan", "entry / keluar tanpa simpan")
    s += state_box(1080, 600, 200, 90, "Selesai", "entry / tampilkan hasil")

    s.append(line(80, 390, 140, 390, arrow=True))
    s.append(line(360, 390, 470, 390, arrow=True))
    s.append(label(415, 373, "[mulai kuis]", 10.5))
    s.append(label(415, 411, "/ reset timer", 10.5))

    s.append(line(690, 380, 780, 310, arrow=True))
    s.append(label(744, 358, "[tinjau]", 10.5, "start"))

    s.append(line(780, 290, 690, 360, arrow=True))
    s.append(label(736, 314, "[kembali]", 10.5, "end"))

    s.append(line(980, 255, 1080, 255, arrow=True))
    s.append(label(1030, 240, "[kirim]", 10.5))

    s.append(line(1180, 300, 1180, 440, arrow=True))
    s.append(label(1192, 365, "[validasi selesai]", 10.5, "start"))
    s.append(label(1192, 381, "/ hitung skor", 10.5, "start"))

    s.append(poly([(470, 360), (410, 360), (410, 125), (470, 125)], arrow=True))
    s.append(label(400, 248, "[timer habis]", 10.5, "end"))
    s.append(label(400, 264, "/ auto-submit", 10.5, "end"))

    s.append(poly([(690, 125), (1000, 125), (1000, 485), (1080, 485)], arrow=True))
    s.append(label(850, 113, "[waktu habis] / lanjut nilai", 10.5))

    s.append(line(1180, 530, 1180, 600, arrow=True))
    s.append(label(1194, 572, "/ simpan poin", 10.5, "start"))

    s.append(poly([(470, 420), (430, 420), (430, 645), (470, 645)], arrow=True))
    s.append(label(422, 535, "[keluar] / konfirmasi", 10.5, "end"))

    s += final_state(580, 735, 18)
    s.append(line(580, 690, 580, 712, arrow=True))
    s += final_state(1180, 735, 18)
    s.append(line(1180, 690, 1180, 712, arrow=True))

    s.append("</svg>")
    return "\n".join(s)


if __name__ == "__main__":
    out = {
        "class-diagram.svg": make_class_diagram(),
        "sm-order.svg": make_sm_order(),
        "sm-kuis.svg": make_sm_kuis(),
    }
    for name, content in out.items():
        with open(os.path.join(BASE, name), "w", encoding="utf-8") as f:
            f.write(content)
        print("tulis", name)
