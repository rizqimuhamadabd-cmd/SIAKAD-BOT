
import streamlit as st
from chatbot_engine import chatbot_response

# ==========================================
# KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="SIAKAD BOT",
    page_icon="🎓",
    layout="wide"
)

# ==========================================
# SESSION STATE
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "selected_menu" not in st.session_state:
    st.session_state.selected_menu = "Chat Akademik"

if "pending_question" not in st.session_state:
    st.session_state.pending_question = ""

# ==========================================
# DATA TOPIK AKADEMIK
# ==========================================

academic_pages = {
    "Jadwal Kuliah": {
        "icon": "📅",
        "description": "Informasi mengenai jadwal perkuliahan mahasiswa.",
        "sections": {
            "Informasi Jadwal Kuliah": [
                "Jadwal kuliah berisi informasi mata kuliah, dosen, waktu, dan ruang perkuliahan.",
                "Mahasiswa perlu memperhatikan jadwal agar tidak melewatkan kegiatan perkuliahan.",
                "Perubahan jadwal mengikuti pengumuman resmi kampus."
            ],
            "Cara Melihat Jadwal": [
                "Buka portal akademik kampus.",
                "Masuk menggunakan akun mahasiswa jika diperlukan.",
                "Pilih menu jadwal perkuliahan.",
                "Periksa hari, jam, mata kuliah, dan ruang kelas."
            ]
        },
        "note": "Informasi jadwal aktual harus diperiksa melalui portal resmi kampus.",
        "question": "Bagaimana cara melihat jadwal kuliah?"
    },

    "UTS dan UAS": {
        "icon": "📝",
        "description": "Informasi mengenai Ujian Tengah Semester dan Ujian Akhir Semester.",
        "sections": {
            "Ujian Tengah Semester (UTS)": [
                "UTS merupakan evaluasi pembelajaran yang dilaksanakan pada pertengahan semester.",
                "Materi ujian umumnya mencakup materi yang telah dipelajari sebelum UTS."
            ],
            "Ujian Akhir Semester (UAS)": [
                "UAS merupakan evaluasi pembelajaran pada akhir semester.",
                "Materi ujian dapat mencakup pembelajaran selama satu semester."
            ],
            "Persiapan Ujian": [
                "Periksa jadwal ujian dari kampus.",
                "Pastikan persyaratan administrasi telah dipenuhi.",
                "Siapkan kartu ujian apabila diwajibkan.",
                "Perhatikan tata tertib ujian."
            ]
        },
        "note": "Tanggal dan ketentuan ujian mengikuti pengumuman resmi kampus.",
        "question": "Bagaimana informasi pelaksanaan UTS dan UAS?"
    },

    "KRS dan KHS": {
        "icon": "📋",
        "description": "Informasi mengenai Kartu Rencana Studi dan Kartu Hasil Studi.",
        "sections": {
            "Kartu Rencana Studi (KRS)": [
                "KRS merupakan dokumen berisi daftar mata kuliah yang direncanakan untuk diambil mahasiswa dalam satu semester.",
                "Pengisian KRS dilakukan sesuai jadwal akademik.",
                "Mahasiswa perlu memperhatikan jumlah SKS dan persyaratan mata kuliah."
            ],
            "Kartu Hasil Studi (KHS)": [
                "KHS merupakan dokumen yang menampilkan hasil studi mahasiswa dalam satu semester.",
                "KHS umumnya memuat mata kuliah, nilai, dan jumlah SKS."
            ],
            "Hal yang Perlu Diperhatikan": [
                "Periksa kembali mata kuliah sebelum menyimpan KRS.",
                "Ikuti proses persetujuan dosen pembimbing akademik jika diperlukan.",
                "Periksa KHS setelah nilai semester diumumkan."
            ]
        },
        "note": "Prosedur KRS dan KHS mengikuti kebijakan akademik kampus.",
        "question": "Bagaimana cara mengisi KRS dan melihat KHS?"
    },

    "Nilai dan IPK": {
        "icon": "📊",
        "description": "Informasi mengenai nilai akademik, IP, dan IPK mahasiswa.",
        "sections": {
            "Nilai Akademik": [
                "Nilai akademik menunjukkan hasil evaluasi mahasiswa dalam suatu mata kuliah.",
                "Penilaian dapat terdiri dari tugas, kuis, kehadiran, UTS, dan UAS."
            ],
            "Indeks Prestasi (IP)": [
                "IP merupakan gambaran prestasi akademik mahasiswa dalam satu semester.",
                "Perhitungannya mempertimbangkan nilai dan bobot SKS mata kuliah."
            ],
            "Indeks Prestasi Kumulatif (IPK)": [
                "IPK merupakan gambaran prestasi akademik mahasiswa secara keseluruhan.",
                "IPK dihitung berdasarkan akumulasi hasil studi dari semester yang telah ditempuh."
            ],
            "Cara Melihat Nilai": [
                "Buka portal akademik kampus.",
                "Masuk menggunakan akun mahasiswa.",
                "Pilih menu nilai atau KHS.",
                "Periksa nilai mata kuliah dan informasi IPK."
            ]
        },
        "note": "Halaman ini berisi penjelasan umum, bukan data nilai atau IPK pribadi mahasiswa.",
        "question": "Bagaimana cara melihat nilai dan IPK?"
    },

    "Pembayaran": {
        "icon": "💳",
        "description": "Informasi mengenai administrasi pembayaran biaya perkuliahan.",
        "sections": {
            "Informasi Pembayaran": [
                "Mahasiswa perlu memperhatikan tagihan biaya pendidikan sesuai ketentuan kampus.",
                "Nominal dan batas waktu pembayaran mengikuti ketetapan kampus."
            ],
            "Langkah Pembayaran": [
                "Periksa tagihan melalui portal akademik atau kanal resmi kampus.",
                "Pilih metode pembayaran yang disediakan.",
                "Lakukan pembayaran sesuai instruksi.",
                "Simpan bukti pembayaran.",
                "Periksa status pembayaran setelah transaksi."
            ]
        },
        "note": "Gunakan hanya kanal pembayaran resmi yang ditetapkan kampus.",
        "question": "Bagaimana prosedur pembayaran kuliah?"
    },

    "Administrasi": {
        "icon": "📄",
        "description": "Informasi mengenai berbagai layanan administrasi akademik.",
        "sections": {
            "Jenis Layanan": [
                "Surat keterangan mahasiswa.",
                "Surat pengantar atau surat rekomendasi.",
                "Legalisir dokumen akademik.",
                "Permohonan transkrip nilai.",
                "Layanan administrasi akademik lainnya."
            ],
            "Prosedur Umum": [
                "Cari informasi persyaratan layanan yang dibutuhkan.",
                "Siapkan dokumen pendukung.",
                "Ajukan permohonan melalui bagian administrasi kampus.",
                "Ikuti proses verifikasi dan pengambilan dokumen."
            ]
        },
        "note": "Persyaratan dan waktu penyelesaian dapat berbeda sesuai kebijakan kampus.",
        "question": "Bagaimana cara mengurus administrasi akademik?"
    },

    "Cuti Kuliah": {
        "icon": "🏖️",
        "description": "Informasi mengenai prosedur pengajuan cuti akademik.",
        "sections": {
            "Pengertian Cuti Kuliah": [
                "Cuti kuliah merupakan izin resmi bagi mahasiswa untuk tidak mengikuti kegiatan akademik dalam periode tertentu.",
                "Cuti harus diajukan sesuai ketentuan akademik kampus."
            ],
            "Prosedur Pengajuan": [
                "Cari informasi persyaratan cuti akademik.",
                "Konsultasikan rencana cuti dengan pihak akademik.",
                "Siapkan dokumen yang diperlukan.",
                "Ajukan permohonan melalui prosedur resmi kampus.",
                "Pastikan status permohonan telah mendapatkan keputusan."
            ]
        },
        "note": "Ketentuan masa cuti, biaya, dan persyaratan mengikuti peraturan kampus.",
        "question": "Bagaimana cara mengurus cuti kuliah?"
    },

    "Wisuda": {
        "icon": "🎓",
        "description": "Informasi mengenai persyaratan dan proses pendaftaran wisuda.",
        "sections": {
            "Persyaratan Umum": [
                "Memenuhi ketentuan akademik untuk kelulusan.",
                "Menyelesaikan kewajiban administrasi.",
                "Memenuhi persyaratan dokumen kelulusan.",
                "Mengikuti proses pendaftaran wisuda."
            ],
            "Tahapan Pendaftaran": [
                "Periksa pengumuman resmi wisuda.",
                "Pastikan seluruh persyaratan kelulusan terpenuhi.",
                "Siapkan dokumen yang diminta.",
                "Lakukan pendaftaran sesuai jadwal.",
                "Periksa informasi pelaksanaan wisuda."
            ]
        },
        "note": "Jadwal dan persyaratan wisuda mengikuti pengumuman resmi universitas.",
        "question": "Apa saja persyaratan wisuda?"
    },

    "Beasiswa": {
        "icon": "🏅",
        "description": "Informasi mengenai program bantuan pendidikan dan beasiswa.",
        "sections": {
            "Jenis Beasiswa": [
                "Beasiswa berdasarkan prestasi akademik.",
                "Beasiswa berdasarkan prestasi nonakademik.",
                "Beasiswa bantuan finansial.",
                "Program beasiswa dari pemerintah atau lembaga tertentu."
            ],
            "Persyaratan Umum": [
                "Memenuhi kriteria program beasiswa.",
                "Menyiapkan dokumen identitas dan akademik.",
                "Melengkapi formulir pendaftaran.",
                "Mengikuti proses seleksi jika diwajibkan."
            ],
            "Cara Mendapatkan Informasi": [
                "Periksa pengumuman resmi universitas.",
                "Perhatikan persyaratan dan batas waktu pendaftaran.",
                "Hubungi bagian kemahasiswaan untuk informasi lebih lanjut."
            ]
        },
        "note": "Ketersediaan program dan persyaratan beasiswa bergantung pada penyelenggara.",
        "question": "Bagaimana cara mendapatkan beasiswa?"
    }
}

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #F4F7FC;
}

header {
    background-color: transparent;
}

.main-title {
    background: linear-gradient(120deg, #102A43, #1D4E89);
    padding: 28px;
    border-radius: 16px;
    color: white;
    margin-bottom: 20px;
}

.main-title h1 {
    color: white;
    margin-bottom: 5px;
    font-size: 30px;
}

.main-title p {
    color: #DCE8F5;
    margin: 0;
}

[data-testid="stSidebar"] {
    background-color: #102A43;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

[data-testid="stSidebar"] button {
    background-color: #1D4E89 !important;
    border: 1px solid #426B96 !important;
    border-radius: 8px !important;
}

[data-testid="stSidebar"] button:hover {
    background-color: #315F91 !important;
}

[data-testid="stSidebar"] button p,
[data-testid="stSidebar"] button span {
    color: white !important;
    font-weight: 600 !important;
}

div[data-testid="stChatMessage"] {
    background-color: white;
    border-radius: 12px;
    padding: 15px;
    border: 1px solid #E1E8F0;
    margin-bottom: 12px;
}

div[data-testid="stChatInput"] {
    border-radius: 12px;
}

.info-card {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #E1E8F0;
    margin-bottom: 12px;
}

.small-text {
    color: #64748B;
    font-size: 14px;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# FUNGSI NAVIGASI
# ==========================================

def buka_halaman(nama):
    st.session_state.selected_menu = nama
    st.rerun()


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🎓 SIAKAD BOT")
    st.caption("Sistem Informasi Akademik")

    st.divider()
    st.subheader("📚 Menu Utama")

    main_menus = [
        ("💬 Chat Akademik", "Chat Akademik"),
        ("🧠 Informasi Proses AI", "Informasi Proses AI"),
        ("📖 Panduan Penggunaan", "Panduan Penggunaan")
    ]

    for label, page in main_menus:
        if st.button(label, use_container_width=True, key=f"menu_{page}"):
            buka_halaman(page)

    st.divider()
    st.subheader("📌 Topik Akademik")

    for topic, data in academic_pages.items():
        label = f"{data['icon']} {topic}"

        if st.button(label, use_container_width=True, key=f"topic_{topic}"):
            buka_halaman(topic)

    st.divider()

    if st.button("🗑️ Hapus Percakapan", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pending_question = ""
        st.rerun()

    st.caption("SIAKAD BOT | Proyek UAS Kecerdasan Buatan")

# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div class="main-title">
    <h1>🎓 SIAKAD BOT</h1>
    <p>Asisten Cerdas Informasi Akademik Mahasiswa</p>
    <p>Selamat datang! Ada yang bisa saya bantu hari ini?</p>
</div>
""", unsafe_allow_html=True)

# ==========================================
# HALAMAN CHAT AKADEMIK
# ==========================================

if st.session_state.selected_menu == "Chat Akademik":

    st.subheader("💬 Chat Akademik")
    st.write("Silakan ajukan pertanyaan seputar informasi akademik.")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="info-card">
            <h4>🤖 Metode AI</h4>
            <p class="small-text">Rule-Based System</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-card">
            <h4>🧠 Pengenalan</h4>
            <p class="small-text">Intent Recognition</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="info-card">
            <h4>📚 Knowledge Base</h4>
            <p class="small-text">11 Kategori Akademik</p>
        </div>
        """, unsafe_allow_html=True)

    with st.expander("💡 Contoh pertanyaan yang bisa diajukan"):
        st.write("""
        - Bagaimana cara melihat jadwal kuliah?
        - Apa itu KRS?
        - Apa perbedaan KRS dan KHS?
        - Kapan pelaksanaan UAS?
        - Bagaimana cara mengurus cuti kuliah?
        - Bagaimana cara melihat nilai?
        - Bagaimana prosedur pembayaran kuliah?
        - Apa persyaratan wisuda?
        - Bagaimana cara mendapatkan beasiswa?
        """)

    st.divider()

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

            if message["role"] == "assistant" and "details" in message:

                details = message["details"]

                with st.expander("🧠 Lihat Proses Penalaran AI"):

                    st.write("**Intent yang dikenali:**")
                    st.code(details["intent"])

                    st.write("**Kata kunci yang cocok:**")

                    if details["matched_keywords"]:
                        st.write(", ".join(details["matched_keywords"]))
                    else:
                        st.write("Tidak ditemukan kata kunci yang cocok.")

                    st.write("**Proses pengambilan keputusan:**")

                    if details["intent"] == "fallback":
                        st.warning(
                            "Sistem tidak menemukan kategori yang sesuai. "
                            "Chatbot menggunakan mekanisme fallback."
                        )
                    else:
                        st.success(
                            "Sistem menemukan kata kunci yang sesuai dengan "
                            "basis pengetahuan dan memilih jawaban berdasarkan intent."
                        )

    user_input = st.chat_input(
        "Ketik pertanyaan akademik kamu di sini...",
        key="chat_input"
    )

    # Pertanyaan yang dikirim dari halaman informasi
    if st.session_state.pending_question:
        user_input = st.session_state.pending_question
        st.session_state.pending_question = ""

    if user_input:

        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        result = chatbot_response(user_input)

        st.session_state.messages.append({
            "role": "assistant",
            "content": result["response"],
            "details": {
                "intent": result["intent"],
                "matched_keywords": result["matched_keywords"]
            }
        })

        st.rerun()

# ==========================================
# HALAMAN TOPIK AKADEMIK
# ==========================================

elif st.session_state.selected_menu in academic_pages:

    topic = st.session_state.selected_menu
    data = academic_pages[topic]

    st.subheader(f"{data['icon']} {topic}")
    st.write(data["description"])

    for section_title, items in data["sections"].items():

        with st.container(border=True):

            st.markdown(f"### {section_title}")

            for item in items:
                st.markdown(f"- {item}")

    st.info(f"ℹ️ {data['note']}")

    st.divider()

    st.write("**Masih punya pertanyaan mengenai topik ini?**")

    if st.button("💬 Tanyakan kepada Chatbot", use_container_width=True):
        st.session_state.pending_question = data["question"]
        buka_halaman("Chat Akademik")

    if st.button("⬅️ Kembali ke Chat Akademik", use_container_width=True):
        buka_halaman("Chat Akademik")

# ==========================================
# HALAMAN INFORMASI PROSES AI
# ==========================================

elif st.session_state.selected_menu == "Informasi Proses AI":

    st.subheader("🧠 Informasi Proses Kecerdasan Buatan")

    st.write("""
    SIAKAD BOT menggunakan pendekatan Rule-Based System dengan
    teknik Intent Recognition untuk mengenali pertanyaan pengguna
    dan memberikan jawaban berdasarkan basis pengetahuan.
    """)

    explanations = [
        (
            "1. Rule-Based System",
            "Metode yang menggunakan aturan dan kata kunci tertentu untuk menentukan hasil berdasarkan masukan pengguna."
        ),
        (
            "2. Intent Recognition",
            "Proses mengenali maksud pertanyaan pengguna dengan mencocokkan kata kunci yang tersedia di dalam sistem."
        ),
        (
            "3. Knowledge Base",
            "Kumpulan informasi dan aturan yang digunakan chatbot untuk menjawab pertanyaan akademik."
        ),
        (
            "4. Fallback Mechanism",
            "Mekanisme yang digunakan ketika sistem tidak menemukan kata kunci atau kategori yang sesuai."
        )
    ]

    for title, description in explanations:
        with st.container(border=True):
            st.markdown(f"### {title}")
            st.write(description)

    st.markdown("### 5. Alur Kerja Sistem")

    st.code("""
Pengguna memasukkan pertanyaan
          |
          v
Normalisasi teks
          |
          v
Pencocokan kata kunci
          |
          v
Pengenalan intent
          |
          v
Pencarian Knowledge Base
          |
          v
Pemilihan jawaban
          |
          v
Jawaban ditampilkan
          |
          v
Jika tidak cocok -> Fallback
""")

    st.info(
        "Sistem menampilkan intent dan kata kunci yang cocok "
        "sebagai bentuk penjelasan proses pengambilan keputusan."
    )

# ==========================================
# HALAMAN PANDUAN PENGGUNAAN
# ==========================================

elif st.session_state.selected_menu == "Panduan Penggunaan":

    st.subheader("📖 Panduan Penggunaan SIAKAD BOT")

    guides = [
        (
            "1. Membuka Chat Akademik",
            "Pilih menu Chat Akademik pada sidebar untuk membuka percakapan dengan chatbot."
        ),
        (
            "2. Memasukkan Pertanyaan",
            "Ketik pertanyaan mengenai informasi akademik pada kolom chat, kemudian tekan Enter."
        ),
        (
            "3. Menggunakan Topik Akademik",
            "Pilih salah satu topik pada sidebar untuk membaca informasi yang tersedia."
        ),
        (
            "4. Bertanya dari Halaman Informasi",
            "Gunakan tombol Tanyakan kepada Chatbot untuk mengirim pertanyaan sesuai topik yang sedang dibuka."
        ),
        (
            "5. Melihat Proses Penalaran AI",
            "Buka bagian Lihat Proses Penalaran AI pada jawaban chatbot untuk mengetahui intent dan kata kunci yang dikenali."
        ),
        (
            "6. Menghapus Percakapan",
            "Tekan tombol Hapus Percakapan pada sidebar untuk membersihkan riwayat chat."
        )
    ]

    for title, description in guides:
        with st.container(border=True):
            st.markdown(f"### {title}")
            st.write(description)

    st.info(
        "SIAKAD BOT merupakan prototipe akademik. "
        "Informasi disediakan berdasarkan pengetahuan yang telah dimasukkan ke dalam sistem."
    )

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown("""
<div style="text-align:center; padding:15px;">
    <p style="color:#64748B;">
        SIAKAD BOT | Artificial Intelligence Project
    </p>
    <p style="color:#94A3B8; font-size:12px;">
        Sistem Informasi Akademik Berbasis Kecerdasan Buatan
    </p>
</div>
""", unsafe_allow_html=True)
