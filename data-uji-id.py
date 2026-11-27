#!/usr/bin/env python3
"""Generate clearly synthetic Indonesian-style test records (standard library only)."""

import argparse
import csv
import json
import random
import sys
from datetime import date, datetime, time, timedelta


FIRST_NAMES = [
    "Adi", "Agus", "Aisyah", "Ayu", "Bima", "Citra", "Dewi", "Dimas",
    "Eka", "Fajar", "Fitri", "Gita", "Hana", "Indra", "Intan", "Joko",
    "Laras", "Made", "Nadia", "Putri", "Raka", "Rani", "Rizky", "Sari",
    "Teguh", "Wahyu", "Wulan", "Yusuf", "Zahra",
]
MALE_FIRST_NAMES = ["Adi", "Agus", "Bima", "Dimas", "Fajar", "Indra", "Joko", "Made", "Raka", "Rizky", "Teguh", "Wahyu", "Yusuf"]
FEMALE_FIRST_NAMES = ["Aisyah", "Ayu", "Citra", "Dewi", "Fitri", "Gita", "Hana", "Intan", "Laras", "Nadia", "Putri", "Rani", "Sari", "Wulan", "Zahra"]
LAST_NAMES = [
    "Ananda", "Cahya", "Darmawan", "Firmansyah", "Hidayat", "Kusuma",
    "Maulana", "Nugraha", "Pratama", "Saputra", "Wijaya", "Permata",
]
PROVINCES = [
    ("Aceh", ["Banda Aceh", "Lhokseumawe"]),
    ("Bali", ["Denpasar", "Singaraja"]),
    ("Banten", ["Serang", "Tangerang"]),
    ("Jawa Barat", ["Bandung", "Bogor", "Cirebon"]),
    ("Jawa Tengah", ["Semarang", "Surakarta", "Tegal"]),
    ("Jawa Timur", ["Surabaya", "Malang", "Kediri"]),
    ("Kalimantan Timur", ["Samarinda", "Balikpapan"]),
    ("Sulawesi Selatan", ["Makassar", "Parepare"]),
    ("Sumatera Barat", ["Padang", "Bukittinggi"]),
    ("Sumatera Utara", ["Medan", "Pematangsiantar"]),
]
STREET_NAMES = ["Melati", "Kenanga", "Anggrek", "Cendana", "Merpati", "Pahlawan", "Nusantara"]
JOBS = ["Guru", "Perawat", "Wiraswasta", "Desainer", "Petani", "Koki", "Programmer", "Mahasiswa", "Pustakawan", "Teknisi"]
EDUCATION_LEVELS = ["SMA/SMK", "Diploma", "S1", "S2", "S3"]
DREAMS = ["Dokter", "Guru", "Pengusaha", "Insinyur", "Seniman", "Atlet", "Ilmuwan", "Membahagiakan keluarga"]
MARITAL_STATUSES = ["belum menikah", "menikah", "cerai"]
COMPANIES = ["PT Contoh Nusantara", "CV Karya Fiktif", "Studio Demo", "Toko Simulasi"]
INTERESTS = ["memasak", "membaca", "teknologi", "berkebun", "musik", "olahraga", "fotografi", "wisata", "film"]
PRODUCT_CATEGORIES = ["buku", "elektronik", "pakaian", "makanan", "perlengkapan rumah", "olahraga"]
FIELDS = [
    "id", "name", "email", "phone", "nik_sintetis", "gender", "birth_date",
    "occupation", "education", "marital_status", "spouse_name", "children_count",
    "birth_order", "siblings_total_including_self", "father_name", "mother_name",
    "dream", "username", "account_status", "registered_at", "email_verified",
    "preferred_language", "timezone", "preferred_contact_channel", "marketing_opt_in",
    "company_name", "years_experience", "interests", "bio", "customer_segment",
    "favorite_category", "preferred_payment_method", "preferred_shipping_method",
    "street_address", "city", "province", "postal_code",
]


def make_record(index: int, rng: random.Random) -> dict:
    gender = rng.choice(["perempuan", "laki-laki"])
    first = rng.choice(FEMALE_FIRST_NAMES if gender == "perempuan" else MALE_FIRST_NAMES)
    last = rng.choice(LAST_NAMES)
    name = f"{first} {last}"
    marital_status = rng.choice(MARITAL_STATUSES)
    spouse_names = MALE_FIRST_NAMES if gender == "perempuan" else FEMALE_FIRST_NAMES
    spouse_name = f"{rng.choice(spouse_names)} {rng.choice(LAST_NAMES)}" if marital_status == "menikah" else ""
    children_count = rng.randint(0, 4) if marital_status != "belum menikah" else 0
    siblings_total = rng.randint(1, 8)
    occupation = rng.choice(JOBS)
    registration_day = date(2020, 1, 1) + timedelta(days=rng.randrange(0, 2400))
    registered_at = datetime.combine(registration_day, time(hour=rng.randrange(0, 24), minute=rng.randrange(0, 60)))
    interests = "; ".join(rng.sample(INTERESTS, k=3))
    province, cities = rng.choice(PROVINCES)
    birth = date(1980, 1, 1) + timedelta(days=rng.randrange(0, 7000))
    experience_ceiling = max(0, 2026 - birth.year - 18)
    # These identifiers/contact values are deliberately invalid and synthetic.
    return {
        "id": index,
        "name": name,
        "email": f"user{index:04d}@example.invalid",
        "phone": f"+62-TEST-{index:06d}",
        # Invalid region prefix (000000); never use as a real NIK or for validation.
        "nik_sintetis": f"000000{index:010d}",
        "gender": gender,
        "birth_date": birth.isoformat(),
        "occupation": occupation,
        "education": rng.choice(EDUCATION_LEVELS),
        "marital_status": marital_status,
        "spouse_name": spouse_name,
        "children_count": children_count,
        "birth_order": rng.randint(1, siblings_total),
        "siblings_total_including_self": siblings_total,
        "father_name": f"{rng.choice(MALE_FIRST_NAMES)} {rng.choice(LAST_NAMES)}",
        "mother_name": f"{rng.choice(FEMALE_FIRST_NAMES)} {rng.choice(LAST_NAMES)}",
        "dream": rng.choice(DREAMS),
        "username": f"demo_user_{index:05d}",
        "account_status": rng.choice(["active", "pending", "suspended"]),
        "registered_at": registered_at.isoformat(timespec="minutes"),
        "email_verified": rng.choice([True, False]),
        "preferred_language": "id-ID",
        "timezone": "Asia/Jakarta",
        "preferred_contact_channel": rng.choice(["email", "phone", "chat"]),
        "marketing_opt_in": rng.choice([True, False]),
        "company_name": "" if occupation == "Mahasiswa" else rng.choice(COMPANIES),
        "years_experience": 0 if occupation == "Mahasiswa" else rng.randint(0, experience_ceiling),
        "interests": interests,
        "bio": f"Profil demo sintetis untuk {name}.",
        "customer_segment": rng.choice(["new", "regular", "returning"]),
        "favorite_category": rng.choice(PRODUCT_CATEGORIES),
        "preferred_payment_method": rng.choice(["transfer (simulasi)", "ewallet (simulasi)", "COD (simulasi)"]),
        "preferred_shipping_method": rng.choice(["reguler (simulasi)", "ekspres (simulasi)", "pickup (simulasi)"]),
        "street_address": f"Jl. {rng.choice(STREET_NAMES)} No. {rng.randint(1, 99)} (fiktif)",
        "city": rng.choice(cities),
        "province": province,
        "postal_code": f"{rng.randint(10000, 99999)}",
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Buat data uji sintetis bergaya Indonesia (tanpa dependensi eksternal)."
    )
    parser.add_argument("-n", "--count", type=int, default=10, help="jumlah baris (1–100000; default: 10)")
    parser.add_argument("-f", "--format", choices=["json", "csv"], default="json", help="format keluaran")
    parser.add_argument("--seed", type=int, help="seed untuk hasil yang dapat diulang")
    parser.add_argument("-o", "--output", help="file keluaran; default: stdout")
    args = parser.parse_args()
    if not 1 <= args.count <= 100000:
        parser.error("--count harus antara 1 dan 100000")

    rng = random.Random(args.seed)
    records = [make_record(i, rng) for i in range(1, args.count + 1)]
    if args.format == "json":
        rendered = json.dumps(records, ensure_ascii=False, indent=2) + "\n"
    else:
        from io import StringIO
        buffer = StringIO(newline="")
        writer = csv.DictWriter(buffer, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(records)
        rendered = buffer.getvalue()

    if args.output:
        with open(args.output, "w", encoding="utf-8", newline="") as file:
            file.write(rendered)
    else:
        sys.stdout.write(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
