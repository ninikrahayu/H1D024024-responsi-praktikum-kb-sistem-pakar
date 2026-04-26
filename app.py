import streamlit as st

st.set_page_config(
    page_title="Sistem Pakar Jaringan Internet",
    page_icon=":computer:",
    layout="centered",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    background-color: #F0F4F8;
}

.hero {
    background: linear-gradient(135deg, #1E3A5F 0%, #2a5298 100%);
    border-radius: 20px;
    padding: 32px 36px;
    margin-bottom: 28px;
    color: white;
    text-align: center;
}
.hero h1 { font-size: 1.7rem; font-weight: 800; margin: 0 0 6px 0; }
.hero p  { font-size: 0.92rem; opacity: 0.8; margin: 0; }

.progress-wrap {
    background: #E2E8F0;
    border-radius: 999px;
    height: 8px;
    margin-bottom: 6px;
    overflow: hidden;
}
.progress-fill {
    height: 8px;
    border-radius: 999px;
    background: linear-gradient(90deg, #1E3A5F, #3b82f6);
    transition: width 0.4s ease;
}
.progress-label {
    font-size: 0.78rem;
    color: #64748B;
    text-align: right;
    margin-bottom: 20px;
}

.q-card {
    background: white;
    border-radius: 20px;
    padding: 40px 36px;
    box-shadow: 0 4px 24px rgba(0,0,0,0.08);
    text-align: center;
    margin-bottom: 20px;
}
.q-kode {
    display: inline-block;
    background: #EFF6FF;
    color: #1E3A5F;
    font-weight: 700;
    font-size: 0.78rem;
    padding: 4px 14px;
    border-radius: 999px;
    margin-bottom: 16px;
    letter-spacing: 0.5px;
}
.q-text {
    font-size: 1.4rem;
    font-weight: 700;
    color: #1E3A5F;
    line-height: 1.4;
    margin-bottom: 8px;
}
.q-sub {
    font-size: 0.85rem;
    color: #94A3B8;
    margin-bottom: 32px;
}

.answered-wrap {
    background: white;
    border-radius: 14px;
    padding: 18px 20px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.05);
    margin-bottom: 20px;
}
.answered-title {
    font-size: 0.75rem;
    font-weight: 600;
    color: #64748B;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-bottom: 12px;
}
.pill {
    display: inline-block;
    padding: 4px 12px;
    border-radius: 999px;
    font-size: 0.76rem;
    font-weight: 600;
    margin: 3px;
}
.pill-ya    { background: #dcfce7; color: #15803d; }
.pill-tidak { background: #fee2e2; color: #b91c1c; }

.result-hero {
    background: linear-gradient(135deg, #1E3A5F 0%, #2a5298 100%);
    border-radius: 20px;
    padding: 36px;
    color: white;
    text-align: center;
    margin-bottom: 20px;
}
.result-icon { font-size: 3.5rem; margin-bottom: 10px; }
.result-nama { font-size: 1.6rem; font-weight: 800; margin-bottom: 8px; }
.result-pct  { font-size: 3rem; font-weight: 800; margin-bottom: 4px; }
.result-kat  {
    display: inline-block; padding: 4px 16px; border-radius: 999px;
    font-size: 0.82rem; font-weight: 600; margin-bottom: 0;
}
.kat-tinggi { background:rgba(134,239,172,0.3); color:#bbf7d0; }
.kat-sedang { background:rgba(253,224,71,0.3); color:#fef08a; }
.kat-rendah { background:rgba(252,165,165,0.3); color:#fecaca; }

.detail-card {
    background: white;
    border-radius: 14px;
    padding: 20px 24px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.05);
    margin-bottom: 16px;
}
.detail-card h4 { color: #1E3A5F; font-size: 0.9rem; font-weight: 700; margin: 0 0 12px 0; }

.rekom-box {
    background: #EFF6FF;
    border-left: 4px solid #1E3A5F;
    border-radius: 0 10px 10px 0;
    padding: 12px 16px;
    color: #1E3A5F;
    font-size: 0.88rem;
    line-height: 1.5;
}

.all-row {
    display: flex; align-items: center; justify-content: space-between;
    padding: 8px 0; border-bottom: 1px solid #F1F5F9;
    font-size: 0.87rem;
}
.all-row:last-child { border-bottom: none; }

div[data-testid="stHorizontalBlock"] > div { gap: 12px !important; }
</style>
""", unsafe_allow_html=True)

GEJALA = [
    ("G1",  "Tidak bisa connect ke WiFi",              "Perangkat tidak terdeteksi oleh jaringan WiFi"),
    ("G2",  "WiFi terhubung tapi tidak ada internet",  "Ikon WiFi aktif namun halaman tidak bisa dibuka"),
    ("G3",  "Internet terasa sangat lambat",           "Kecepatan jauh di bawah normal / buffering terus"),
    ("G4",  "Sinyal WiFi lemah atau tidak stabil",     "Indikator sinyal hanya 1-2 bar"),
    ("G5",  "Koneksi sering putus lalu nyambung lagi", "Disconnect berulang tanpa sebab jelas"),
    ("G6",  "Semua perangkat tidak bisa internet",     "Laptop, HP, TV — semuanya bermasalah"),
    ("G7",  "Hanya satu perangkat yang bermasalah",    "Perangkat lain di rumah bisa internet normal"),
    ("G8",  "Lampu indikator router berwarna merah",   "LED power/internet pada router menyala merah"),
    ("G9",  "Muncul pesan DNS error di browser",       "ERR_NAME_NOT_RESOLVED atau sejenisnya"),
    ("G10", "Banyak pengguna aktif dalam jaringan",    "Banyak orang/perangkat pakai WiFi bersamaan"),
]

MASALAH = {
    "P1": "Gangguan ISP",
    "P2": "Masalah Router",
    "P3": "Sinyal Lemah",
    "P4": "DNS Bermasalah",
    "P5": "Jaringan Padat",
    "P6": "Masalah Perangkat",
}

ICON_MASALAH = {
    "P1": "🏢", "P2": "📡", "P3": "📶",
    "P4": "🌐", "P5": "👥", "P6": "💻",
}

RULES = [
    {"id": "R1",  "gejala": ["G2","G6"],        "masalah": "P1"},
    {"id": "R2",  "gejala": ["G2","G8"],        "masalah": "P1"},
    {"id": "R3",  "gejala": ["G3","G6"],        "masalah": "P1"},
    {"id": "R4",  "gejala": ["G5","G6"],        "masalah": "P1"},
    {"id": "R5",  "gejala": ["G2","G3","G6"],   "masalah": "P1"},
    {"id": "R6",  "gejala": ["G1","G8"],        "masalah": "P2"},
    {"id": "R7",  "gejala": ["G5","G8"],        "masalah": "P2"},
    {"id": "R8",  "gejala": ["G1","G5"],        "masalah": "P2"},
    {"id": "R9",  "gejala": ["G3","G5"],        "masalah": "P2"},
    {"id": "R10", "gejala": ["G1","G3","G5"],   "masalah": "P2"},
    {"id": "R11", "gejala": ["G4"],             "masalah": "P3"},
    {"id": "R12", "gejala": ["G4","G3"],        "masalah": "P3"},
    {"id": "R13", "gejala": ["G4","G5"],        "masalah": "P3"},
    {"id": "R14", "gejala": ["G4","G10"],       "masalah": "P3"},
    {"id": "R15", "gejala": ["G4","G3","G5"],   "masalah": "P3"},
    {"id": "R16", "gejala": ["G2","G9"],        "masalah": "P4"},
    {"id": "R17", "gejala": ["G9"],             "masalah": "P4"},
    {"id": "R18", "gejala": ["G9","G7"],        "masalah": "P4"},
    {"id": "R19", "gejala": ["G9","G3"],        "masalah": "P4"},
    {"id": "R20", "gejala": ["G2","G9","G7"],   "masalah": "P4"},
    {"id": "R21", "gejala": ["G3","G10"],       "masalah": "P5"},
    {"id": "R22", "gejala": ["G5","G10"],       "masalah": "P5"},
    {"id": "R23", "gejala": ["G3","G5","G10"],  "masalah": "P5"},
    {"id": "R24", "gejala": ["G10","G6"],       "masalah": "P5"},
    {"id": "R25", "gejala": ["G3","G10","G6"],  "masalah": "P5"},
    {"id": "R26", "gejala": ["G7"],             "masalah": "P6"},
    {"id": "R27", "gejala": ["G7","G1"],        "masalah": "P6"},
    {"id": "R28", "gejala": ["G7","G9"],        "masalah": "P6"},
    {"id": "R29", "gejala": ["G7","G3"],        "masalah": "P6"},
    {"id": "R30", "gejala": ["G7","G1","G9"],   "masalah": "P6"},
]

REKOMENDASI = {
    "P1": "Hubungi provider internet (ISP) Anda. Cek status gangguan di website atau aplikasi resmi ISP.",
    "P2": "Restart router (cabut listrik 30 detik, nyalakan kembali). Jika terus berlanjut, coba reset ke pengaturan pabrik.",
    "P3": "Dekatkan perangkat ke router. Jika area luas, pertimbangkan WiFi extender atau repeater.",
    "P4": "Ganti DNS ke 8.8.8.8 (Google) atau 1.1.1.1 (Cloudflare) di pengaturan jaringan perangkat Anda.",
    "P5": "Batasi jumlah perangkat aktif di jaringan. Aktifkan fitur QoS di router untuk prioritas bandwidth.",
    "P6": "Cek pengaturan WiFi atau IP di perangkat. Coba forget network lalu reconnect, atau restart perangkat.",
}


def hitung_skor(gejala_aktif: set) -> dict:
    hasil = {pid: {"skor": 0.0, "rule_terbaik": None} for pid in MASALAH}
    for rule in RULES:
        terpenuhi = sum(1 for g in rule["gejala"] if g in gejala_aktif)
        skor_rule = terpenuhi / len(rule["gejala"])
        pid = rule["masalah"]
        if skor_rule > hasil[pid]["skor"]:
            hasil[pid]["skor"] = skor_rule
            hasil[pid]["rule_terbaik"] = rule["id"]
    return hasil


def kategori_skor(skor: float):
    if skor >= 0.7:
        return "Tinggi", "kat-tinggi", "#22c55e"
    elif skor >= 0.4:
        return "Sedang", "kat-sedang", "#eab308"
    else:
        return "Rendah", "kat-rendah", "#ef4444"


if "step" not in st.session_state:
    st.session_state.step = 0
if "jawaban" not in st.session_state:
    st.session_state.jawaban = {}

total_q = len(GEJALA)

st.markdown("""
<div class="hero">
    <h1>🌐 Sistem Pakar Jaringan Internet</h1>
    <p>Diagnosa penyebab gangguan jaringan Anda secara otomatis</p>
</div>
""", unsafe_allow_html=True)

if st.session_state.step == 0:
    st.markdown("""
    <div class="q-card">
        <div style="font-size:3rem; margin-bottom:16px;">🔍</div>
        <div class="q-text">Selamat Datang!</div>
        <div class="q-sub" style="font-size:0.95rem; color:#475569; max-width:420px; margin:0 auto 28px;">
            Sistem ini akan mendiagnosa penyebab gangguan jaringan internet Anda.<br>
            Anda akan ditanya <strong>10 pertanyaan</strong> — cukup jawab <strong>Ya</strong> atau <strong>Tidak</strong>.
        </div>
    </div>
    """, unsafe_allow_html=True)

    col_a, col_b, col_c = st.columns([1, 2, 1])
    with col_b:
        if st.button("Mulai Diagnosa", use_container_width=True, type="primary"):
            st.session_state.step = 1
            st.session_state.jawaban = {}
            st.rerun()

elif 1 <= st.session_state.step <= total_q:
    idx = st.session_state.step - 1
    kode, pertanyaan, sub = GEJALA[idx]

    pct = int((idx / total_q) * 100)
    st.markdown(f"""
    <div class="progress-wrap">
        <div class="progress-fill" style="width:{pct}%;"></div>
    </div>
    <div class="progress-label">Pertanyaan {st.session_state.step} dari {total_q}</div>
    """, unsafe_allow_html=True)

    if st.session_state.jawaban:
        pills_html = ""
        for k, v in st.session_state.jawaban.items():
            cls = "pill-ya" if v else "pill-tidak"
            label = "Ya" if v else "Tidak"
            pills_html += f'<span class="pill {cls}">{k}: {label}</span>'
        st.markdown(f"""
        <div class="answered-wrap">
            <div class="answered-title">Jawaban sebelumnya</div>
            {pills_html}
        </div>
        """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="q-card">
        <div class="q-kode">{kode}</div>
        <div class="q-text">{pertanyaan}</div>
        <div class="q-sub">{sub}</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2, gap="medium")
    with col1:
        if st.button("Ya, saya alami ini", use_container_width=True, type="primary", key=f"ya_{idx}"):
            st.session_state.jawaban[kode] = True
            st.session_state.step += 1
            st.rerun()
    with col2:
        if st.button("Tidak, tidak ada", use_container_width=True, key=f"tidak_{idx}"):
            st.session_state.jawaban[kode] = False
            st.session_state.step += 1
            st.rerun()

    if st.session_state.step > 1:
        st.markdown("<div style='margin-top:12px;'>", unsafe_allow_html=True)
        col_back, _, _ = st.columns([1, 1, 1])
        with col_back:
            if st.button("Kembali", key="back_btn"):
                prev_kode = GEJALA[idx - 1][0]
                if prev_kode in st.session_state.jawaban:
                    del st.session_state.jawaban[prev_kode]
                st.session_state.step -= 1
                st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

elif st.session_state.step > total_q:
    gejala_aktif = {k for k, v in st.session_state.jawaban.items() if v}
    hasil = hitung_skor(gejala_aktif)
    sorted_hasil = sorted(hasil.items(), key=lambda x: x[1]["skor"], reverse=True)

    top_pid, top_data = sorted_hasil[0]
    top_pct = int(top_data["skor"] * 100)
    top_kat, top_kat_cls, top_color = kategori_skor(top_data["skor"])

    ada_hasil = top_data["skor"] > 0

    if ada_hasil:
        st.markdown(f"""
        <div class="result-hero">
            <div class="result-icon">{ICON_MASALAH[top_pid]}</div>
            <div class="result-nama">{MASALAH[top_pid]}</div>
            <div class="result-pct">{top_pct}%</div>
            <span class="result-kat {top_kat_cls}">Keyakinan {top_kat}</span>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="detail-card">
            <h4>💡 Rekomendasi Tindakan</h4>
            <div class="rekom-box">{REKOMENDASI[top_pid]}</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="detail-card"><h4>📊 Semua Kemungkinan Masalah</h4>', unsafe_allow_html=True)
        for pid, data in sorted_hasil:
            if data["skor"] == 0:
                continue
            pct_r = int(data["skor"] * 100)
            _, _, bar_color = kategori_skor(data["skor"])
            st.markdown(f"""
            <div class="all-row">
                <span>
                    <strong>{ICON_MASALAH[pid]} {MASALAH[pid]}</strong>
                    <span style="color:#94A3B8; font-size:0.78rem; margin-left:8px;">{data['rule_terbaik']}</span>
                </span>
                <div style="text-align:right; min-width:110px;">
                    <span style="font-weight:700; color:#1E3A5F;">{pct_r}%</span>
                    <div style="background:#E2E8F0; border-radius:999px; height:8px; width:80px; margin-left:auto; margin-top:4px;">
                        <div style="width:{pct_r}%; background:{bar_color}; border-radius:999px; height:8px;"></div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        gejala_dict = {k: (p, s) for k, p, s in GEJALA}
        ya_html = "".join(
            [f'<span class="pill pill-ya" style="font-size:0.82rem; padding:5px 14px; margin:3px;">{k} – {gejala_dict[k][0]}</span>'
             for k, v in st.session_state.jawaban.items() if v]
        ) or '<span style="color:#94A3B8; font-size:0.85rem;">Tidak ada gejala yang dipilih</span>'

        st.markdown(f"""
        <div class="detail-card">
            <h4>Gejala yang Anda Alami</h4>
            {ya_html}
        </div>
        """, unsafe_allow_html=True)

    else:
        st.markdown("""
        <div class="q-card" style="padding:60px 36px;">
            <div style="font-size:2.5rem; margin-bottom:12px;">🔎</div>
            <div class="q-text">Tidak Ditemukan Pola</div>
            <div class="q-sub">Tidak ada gejala yang cukup untuk menentukan diagnosis. Coba ulangi dan pilih gejala yang lebih spesifik.</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='margin-top:8px;'>", unsafe_allow_html=True)
    col_a, col_b, col_c = st.columns([1, 2, 1])
    with col_b:
        if st.button("Ulangi Diagnosa", use_container_width=True, type="primary"):
            st.session_state.step = 0
            st.session_state.jawaban = {}
            st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("""
<hr style="margin-top:40px; border:none; border-top:1px solid #E2E8F0;">
<p style="text-align:center; color:#94A3B8; font-size:0.76rem;">
    Sistem Pakar Diagnosa Jaringan Internet · Forward Chaining · Rule-Based Inference
</p>
""", unsafe_allow_html=True)
