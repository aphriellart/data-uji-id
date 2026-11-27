#!/usr/bin/env python3
"""Generate clearly synthetic Indonesian-style test records (standard library only)."""

import argparse
import csv
import json
import random
import sys
from datetime import date, datetime, time, timedelta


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
    "id", "name", "email", "phone", "nik_sintetis", "gender", "birth_date", "age",
    "occupation", "education", "marital_status", "spouse_name", "children_count",
    "birth_order", "siblings_total_including_self", "father_name", "mother_name",
    "dream", "username", "account_status", "registered_at", "email_verified",
    "preferred_language", "timezone", "preferred_contact_channel", "marketing_opt_in",
    "company_name", "years_experience", "interests", "bio", "customer_segment",
    "favorite_category", "preferred_payment_method", "preferred_shipping_method",
    "street_address", "city", "province", "postal_code",
]
FIELD_GROUPS = {
    "profil": ["id", "name", "gender", "birth_date", "age", "nik_sintetis", "occupation", "education", "dream"],
    "keluarga": ["id", "marital_status", "spouse_name", "children_count", "birth_order", "siblings_total_including_self", "father_name", "mother_name"],
    "akun": ["id", "username", "email", "phone", "account_status", "registered_at", "email_verified", "preferred_language", "timezone", "preferred_contact_channel", "marketing_opt_in"],
    "kontak": ["id", "email", "phone", "street_address", "city", "province", "postal_code"],
    "pekerjaan": ["id", "occupation", "education", "company_name", "years_experience"],
    "preferensi": ["id", "interests", "dream", "preferred_language", "timezone", "preferred_contact_channel", "marketing_opt_in"],
    "toko": ["id", "customer_segment", "favorite_category", "preferred_payment_method", "preferred_shipping_method"],
    "semua": FIELDS,
}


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
    interests = "; ".join(rng.sample(INTERESTS, k=3))
    province, cities = rng.choice(PROVINCES)
    today = date.today()
    age = rng.randint(18, 70)
    try:
        latest_birthday = today.replace(year=today.year - age)
    except ValueError:  # February 29 in a non-leap year.
        latest_birthday = today.replace(year=today.year - age, day=28)
    birth = latest_birthday - timedelta(days=rng.randrange(365))
    try:
        adult_date = birth.replace(year=birth.year + 18)
    except ValueError:  # February 29 in a non-leap year.
        adult_date = birth.replace(year=birth.year + 18, day=28)
    registration_day = adult_date + timedelta(days=rng.randint(0, max(0, (today - adult_date).days)))
    registered_at = datetime.combine(registration_day, time(hour=rng.randrange(0, 24), minute=rng.randrange(0, 60)))
    experience_ceiling = max(0, age - 18)
    education_limit = 1 if age < 20 else 2 if age < 22 else 3 if age < 24 else 4 if age < 28 else 5
    education_options = EDUCATION_LEVELS[:education_limit]
    if occupation == "Mahasiswa":
        education_options = education_options[:3]
    account_status = rng.choice(["active", "pending", "suspended"])
    email_verified = account_status != "pending" and rng.choice([True, False])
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
        "age": age,
        "occupation": occupation,
        "education": rng.choice(education_options),
        "marital_status": marital_status,
        "spouse_name": spouse_name,
        "children_count": children_count,
        "birth_order": rng.randint(1, siblings_total),
        "siblings_total_including_self": siblings_total,
        "father_name": f"{rng.choice(MALE_FIRST_NAMES)} {rng.choice(LAST_NAMES)}",
        "mother_name": f"{rng.choice(FEMALE_FIRST_NAMES)} {rng.choice(LAST_NAMES)}",
        "dream": rng.choice(DREAMS),
        "username": f"demo_user_{index:05d}",
        "account_status": account_status,
        "registered_at": registered_at.isoformat(timespec="minutes"),
        "email_verified": email_verified,
        "preferred_language": "id-ID",
        "timezone": "Asia/Jakarta",
        "preferred_contact_channel": rng.choice(["email", "phone", "chat"]),
        "marketing_opt_in": email_verified and rng.choice([True, False]),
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


def generate_records(count: int = 10, seed: int | None = None, fields: list[str] | None = None) -> list[dict]:
    """Generate synthetic records. Import this function to use the generator as a library."""
    if not 1 <= count <= 100000:
        raise ValueError("count harus antara 1 dan 100000")
    selected_fields = FIELDS if fields is None else fields
    unknown = [field for field in selected_fields if field not in FIELDS]
    if unknown:
        raise ValueError(f"kolom tidak dikenal: {', '.join(unknown)}")
    rng = random.Random(seed)
    records = [make_record(index, rng) for index in range(1, count + 1)]
    return [{field: record[field] for field in selected_fields} for record in records]


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Buat data uji sintetis bergaya Indonesia (tanpa dependensi eksternal)."
    )
    parser.add_argument("-n", "--count", type=int, default=10, help="jumlah baris (1–100000; default: 10)")
    parser.add_argument("-f", "--format", choices=["json", "csv"], default="json", help="format keluaran")
    parser.add_argument("--seed", type=int, help="seed untuk hasil yang dapat diulang")
    parser.add_argument("--group", action="append", choices=list(FIELD_GROUPS), help="kelompok data; boleh diulang")
    parser.add_argument("--fields", help="kolom pilihan, dipisahkan koma")
    parser.add_argument("-o", "--output", help="file keluaran; default: stdout")
    args = parser.parse_args()
    if not 1 <= args.count <= 100000:
        parser.error("--count harus antara 1 dan 100000")

    if args.fields and args.group:
        parser.error("gunakan --fields atau --group, jangan keduanya")
    if args.fields:
        selected_fields = [field.strip() for field in args.fields.split(",") if field.strip()]
        if not selected_fields:
            parser.error("--fields harus berisi setidaknya satu nama kolom")
        selected_fields = list(dict.fromkeys(selected_fields))
        unknown_fields = [field for field in selected_fields if field not in FIELDS]
        if unknown_fields:
            parser.error(f"kolom tidak dikenal: {', '.join(unknown_fields)}")
    elif args.group:
        selected_fields = list(dict.fromkeys(field for group in args.group for field in FIELD_GROUPS[group]))
    else:
        selected_fields = FIELDS
    records = generate_records(args.count, args.seed, selected_fields)
    if args.format == "json":
        rendered = json.dumps(records, ensure_ascii=False, indent=2) + "\n"
    else:
        from io import StringIO
        buffer = StringIO(newline="")
        writer = csv.DictWriter(buffer, fieldnames=selected_fields)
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
