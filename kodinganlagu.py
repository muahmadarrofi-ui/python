import time

lirik = [
    "Jika Rindu Adalah Doa",

    "Jika rindu adalah doa",
    "maka setiap malam aku menyebut namamu",
    "tanpa suara, tanpa meminta dilihat",
    "cukup agar Tuhan menjagamu",
    "di tempat yang tidak bisa kujangkau.",

    "Aku tidak ingin menjadi yang paling hebat di hidupmu",
    "aku hanya ingin menjadi yang paling tenang.",
    "Tempatmu pulang saat dunia terlalu bising",
    "tempatmu bercerita tanpa takut dihakimi.",

    "Jika kamu adalah rumah",
    "biarlah aku menjadi pintunya.",
    "Tidak selalu kau perhatikan",
    "tapi selalu ada untukmu kembali.",

    "Dan jika suatu hari kamu lelah mencintaiku",
    "jangan pergi diam-diam.",
    "Katakan saja",
    "aku akan belajar lagi mencintaimu",
    "dengan cara yang lebih baik.",
]

for baris in lirik:
    for huruf in baris:
        print(huruf, end='', flush=True)
        time.sleep(0.1) 
    print()
    time.sleep(0.1)

