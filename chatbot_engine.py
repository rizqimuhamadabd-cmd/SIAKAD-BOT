
import re
import random

# ==========================================
# BASIS PENGETAHUAN CHATBOT AKADEMIK
# ==========================================

KNOWLEDGE_BASE = {
    "jadwal": {
        "keywords": [
            "jadwal kuliah", "jadwal", "jam kuliah",
            "jadwal perkuliahan", "jadwal kelas"
        ],
        "responses": [
            "Untuk melihat jadwal kuliah, silakan buka portal akademik kampus dan pilih menu jadwal perkuliahan.",
            "Informasi jadwal kuliah dapat diperiksa melalui portal akademik mahasiswa.",
            "Kamu bisa mengetahui jadwal mata kuliah melalui portal akademik atau menghubungi bagian akademik kampus."
        ]
    },

    "uts": {
        "keywords": [
            "uts", "ujian tengah semester", "jadwal uts"
        ],
        "responses": [
            "UTS merupakan Ujian Tengah Semester. Informasi jadwal dan pelaksanaannya dapat dilihat melalui pengumuman akademik kampus.",
            "Ujian Tengah Semester dilaksanakan sesuai kalender akademik. Silakan periksa pengumuman resmi kampus.",
            "Untuk mengetahui jadwal UTS, kamu dapat mengecek portal akademik atau menghubungi bagian akademik."
        ]
    },

    "uas": {
        "keywords": [
            "uas", "ujian akhir semester", "jadwal uas"
        ],
        "responses": [
            "UAS adalah Ujian Akhir Semester yang dilaksanakan pada akhir semester. Periksa kalender akademik untuk mengetahui jadwalnya.",
            "Jadwal UAS dapat dilihat melalui pengumuman resmi atau portal akademik kampus.",
            "Pastikan kamu memeriksa informasi UAS dari kampus agar tidak melewatkan jadwal ujian."
        ]
    },

    "krs": {
        "keywords": [
            "krs", "rencana studi", "kartu rencana studi",
            "mengisi krs", "pengisian krs"
        ],
        "responses": [
            "KRS adalah Kartu Rencana Studi yang berisi daftar mata kuliah yang akan diambil mahasiswa pada semester berjalan.",
            "Kartu Rencana Studi digunakan mahasiswa untuk menentukan mata kuliah yang akan ditempuh dalam satu semester.",
            "Pengisian KRS dilakukan melalui portal akademik sesuai periode yang telah ditentukan kampus."
        ]
    },

    "khs": {
        "keywords": [
            "khs", "hasil studi", "kartu hasil studi"
        ],
        "responses": [
            "KHS adalah Kartu Hasil Studi yang berisi nilai mata kuliah mahasiswa selama satu semester.",
            "Kartu Hasil Studi dapat digunakan untuk melihat hasil nilai yang diperoleh setelah menyelesaikan perkuliahan.",
            "Untuk memeriksa KHS, silakan masuk ke portal akademik mahasiswa."
        ]
    },

    "nilai": {
        "keywords": [
            "nilai", "ipk", "indeks prestasi",
            "indeks prestasi kumulatif", "ips"
        ],
        "responses": [
            "Informasi nilai dan IPK dapat diperiksa melalui portal akademik mahasiswa.",
            "Kamu dapat melihat hasil nilai mata kuliah melalui menu nilai pada portal akademik kampus.",
            "IPK merupakan Indeks Prestasi Kumulatif yang menggambarkan pencapaian akademik mahasiswa."
        ]
    },

    "pembayaran": {
        "keywords": [
            "pembayaran", "bayar", "biaya kuliah",
            "ukt", "uang kuliah", "tagihan kuliah"
        ],
        "responses": [
            "Informasi biaya kuliah dan pembayaran dapat diperoleh melalui bagian keuangan kampus.",
            "Untuk mengetahui tagihan kuliah, silakan periksa portal pembayaran akademik atau hubungi bagian keuangan.",
            "Pastikan kamu melakukan pembayaran sesuai jadwal dan ketentuan yang ditetapkan kampus."
        ]
    },

    "administrasi": {
        "keywords": [
            "administrasi", "surat", "legalisir",
            "surat keterangan", "tata usaha"
        ],
        "responses": [
            "Untuk keperluan administrasi akademik, silakan menghubungi bagian tata usaha kampus.",
            "Pengurusan dokumen akademik dapat dilakukan melalui bagian administrasi sesuai prosedur kampus.",
            "Jika membutuhkan surat atau legalisir, kamu dapat menghubungi petugas administrasi kampus."
        ]
    },

    "beasiswa": {
        "keywords": [
            "beasiswa", "persyaratan beasiswa",
            "pendaftaran beasiswa", "program beasiswa",
            "seleksi beasiswa", "daftar beasiswa",
            "mendapatkan beasiswa"
        ],
        "responses": [
            "Untuk mendapatkan beasiswa, mahasiswa dapat memeriksa pengumuman resmi kampus dan menghubungi bagian kemahasiswaan. Persyaratan mengikuti ketentuan program beasiswa.",
            "Informasi pendaftaran beasiswa dapat diperoleh melalui bagian kemahasiswaan. Pastikan kamu menyiapkan dokumen sesuai persyaratan.",
            "Beasiswa biasanya memiliki persyaratan dan jadwal pendaftaran tertentu. Silakan periksa informasi resmi dari pihak kampus.",
            "Untuk mengetahui proses seleksi beasiswa, kamu dapat menghubungi bagian kemahasiswaan atau melihat pengumuman resmi kampus."
        ]
    },

    "cuti": {
        "keywords": [
            "cuti", "cuti kuliah", "mengurus cuti",
            "pengajuan cuti", "berhenti sementara"
        ],
        "responses": [
            "Pengajuan cuti kuliah dilakukan melalui prosedur administrasi akademik kampus. Silakan menghubungi bagian akademik untuk informasi lebih lanjut.",
            "Jika ingin mengambil cuti kuliah, mahasiswa perlu mengajukan permohonan sesuai ketentuan yang berlaku di kampus.",
            "Proses pengajuan cuti dapat ditanyakan kepada bagian akademik atau tata usaha kampus.",
            "Mahasiswa yang ingin mengambil cuti perlu mengikuti prosedur dan melengkapi persyaratan administrasi kampus."
        ]
    },

    "wisuda": {
        "keywords": [
            "wisuda", "kelulusan", "lulus",
            "persyaratan wisuda", "jadwal wisuda"
        ],
        "responses": [
            "Informasi jadwal dan persyaratan wisuda dapat diperoleh melalui bagian akademik kampus.",
            "Untuk mengikuti wisuda, mahasiswa perlu memenuhi persyaratan kelulusan dan administrasi yang ditentukan kampus.",
            "Silakan periksa pengumuman resmi kampus untuk mengetahui jadwal pendaftaran wisuda.",
            "Informasi mengenai proses pendaftaran wisuda dapat ditanyakan kepada bagian akademik."
        ]
    }
}


# ==========================================
# NORMALISASI TEKS
# ==========================================

def normalize_text(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


# ==========================================
# DETEKSI PERTANYAAN AMBIGU
# ==========================================

def is_ambiguous_question(text):
    ambiguous_patterns = [
        r"\bpengajuannya\b",
        r"\bproses pengajuan\b",
        r"\bcara pengajuan\b",
        r"\bbagaimana prosesnya\b",
        r"\bbagaimana caranya\b",
        r"\bprosesnya\b",
        r"\bpersyaratannya\b",
        r"\bsyaratnya\b",
        r"\bbagaimana proses\b"
    ]

    return any(
        re.search(pattern, text)
        for pattern in ambiguous_patterns
    )


# ==========================================
# FUNGSI CHATBOT
# ==========================================

def chatbot_response(user_input):
    text = normalize_text(user_input)

    # Jika input kosong
    if not text:
        return {
            "intent": "empty",
            "response": "Silakan masukkan pertanyaan terlebih dahulu.",
            "matched_keywords": []
        }

    # Mencari intent dan kata kunci
    all_matches = []

    for intent, data in KNOWLEDGE_BASE.items():

        matched = [
            keyword
            for keyword in data["keywords"]
            if re.search(
                r"\b" + re.escape(keyword) + r"\b",
                text
            )
        ]

        if matched:
            score = max(len(keyword) for keyword in matched)

            all_matches.append({
                "intent": intent,
                "matched_keywords": matched,
                "score": score,
                "responses": data["responses"]
            })

    # Memilih intent dengan kecocokan paling spesifik
    if all_matches:
        best_match = max(
            all_matches,
            key=lambda item: (
                item["score"],
                len(item["matched_keywords"])
            )
        )

        selected_response = random.choice(
            best_match["responses"]
        )

        return {
            "intent": best_match["intent"],
            "response": selected_response,
            "matched_keywords": best_match["matched_keywords"]
        }

    # Jika pertanyaan ambigu
    if is_ambiguous_question(text):
        return {
            "intent": "clarification",
            "response": (
                "Boleh diperjelas, pengajuan apa yang ingin kamu ketahui? "
                "Apakah pengajuan cuti kuliah, beasiswa, atau administrasi akademik? "
                "Silakan sebutkan topik yang ingin kamu tanyakan."
            ),
            "matched_keywords": ["pertanyaan ambigu"]
        }

    # Jika pertanyaan tidak dikenali
    return {
        "intent": "fallback",
        "response": (
            "Maaf, saya belum memahami pertanyaan tersebut. "
            "Silakan tanyakan tentang jadwal kuliah, UTS, UAS, "
            "KRS, KHS, nilai, pembayaran, administrasi, "
            "cuti kuliah, wisuda, atau beasiswa."
        ),
        "matched_keywords": []
    }
