
from chatbot_engine import chatbot_response

# Daftar skenario pengujian
test_cases = [
    {
        "input": "Bagaimana cara mengurus cuti kuliah?",
        "expected": "cuti"
    },
    {
        "input": "Bagaimana cara melihat jadwal kuliah?",
        "expected": "jadwal"
    },
    {
        "input": "Apa itu KRS?",
        "expected": "krs"
    },
    {
        "input": "Kapan pelaksanaan UAS?",
        "expected": "uas"
    },
    {
        "input": "Kapan pelaksanaan UTS?",
        "expected": "uts"
    },
    {
        "input": "Apa itu KHS?",
        "expected": "khs"
    },
    {
        "input": "Bagaimana cara melihat nilai?",
        "expected": "nilai"
    },
    {
        "input": "Bagaimana cara membayar UKT?",
        "expected": "pembayaran"
    },
    {
        "input": "Bagaimana mengurus surat legalisir?",
        "expected": "administrasi"
    },
    {
        "input": "Apa persyaratan wisuda?",
        "expected": "wisuda"
    },
    {
        "input": "Bagaimana cara mendapatkan beasiswa?",
        "expected": "beasiswa"
    },
    {
        "input": "Bagaimana cara memesan makanan?",
        "expected": "fallback"
    }
]

print("=== PENGUJIAN SIAKAD BOT ===\n")

success = 0
failed = 0

for i, test in enumerate(test_cases, 1):
    result = chatbot_response(test["input"])

    actual = result["intent"]
    expected = test["expected"]

    status = "BERHASIL" if actual == expected else "GAGAL"

    if actual == expected:
        success += 1
    else:
        failed += 1

    print(f"Pengujian {i}")
    print(f"Input    : {test['input']}")
    print(f"Expected : {expected}")
    print(f"Actual   : {actual}")
    print(f"Status   : {status}")
    print("-" * 40)

total = len(test_cases)
accuracy = (success / total) * 100

print("\n=== HASIL EVALUASI ===")
print(f"Total pengujian : {total}")
print(f"Berhasil        : {success}")
print(f"Gagal           : {failed}")
print(f"Akurasi         : {accuracy:.2f}%")
