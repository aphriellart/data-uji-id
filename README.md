# Data Uji ID

Generator data uji sintetis bergaya Indonesia untuk demo, pengujian UI, dan pengembangan lokal. CLI memakai Python 3.10+ tanpa dependensi tambahan.

## Demo browser

Buka [demo Data Uji ID](https://aphriellart.github.io/data-uji-id/) untuk memilih kolom, format JSON/CSV, jumlah record, dan seed. Demo berjalan di browser tanpa mengirim data ke server. Untuk menjalankannya dari checkout lokal, gunakan `python3 -m http.server 8000`, lalu buka `http://localhost:8000`.

> Semua data yang dihasilkan bersifat sintetis. Email memakai domain `.invalid`, nomor telepon memakai format `+62-TEST-...`, dan `nik_sintetis` memakai awalan wilayah `000000`; semuanya sengaja tidak valid. Metode pembayaran/pengiriman hanya label simulasi, tanpa nomor rekening atau kartu. Jangan gunakan data ini untuk menghubungi, mengidentifikasi, atau memvalidasi orang sungguhan. Nama kota/provinsi hanya contoh; alamat dan kode pos tidak diverifikasi.

## Mulai cepat

```bash
python3 data-uji-id.py --count 5 --seed 42
python3 data-uji-id.py --count 20 --format csv --output data.csv
python3 data-uji-id.py --count 10 --group profil --group keluarga
python3 data-uji-id.py --count 10 --fields id,name,email,city --format csv
```

Tanpa opsi, program mencetak 10 record JSON ke terminal. Gunakan `--seed` untuk menghasilkan keluaran yang sama saat dijalankan ulang.

## Opsi

| Opsi | Keterangan |
| --- | --- |
| `-n`, `--count` | Jumlah record, 1 sampai 100000 (default: 10) |
| `-f`, `--format` | `json` atau `csv` (default: `json`) |
| `--seed` | Seed angka untuk hasil berulang |
| `--group` | Kelompok `profil`, `keluarga`, `akun`, `kontak`, `pekerjaan`, `preferensi`, `toko`, atau `semua`; boleh diulang |
| `--fields` | Daftar nama kolom yang dipisahkan koma; tidak dapat digabung dengan `--group` |
| `-o`, `--output` | Simpan ke file; tanpa opsi ini keluaran dikirim ke stdout |

## Data yang dihasilkan

- **Identitas demo:** `id`, `name`, `gender`, `birth_date`, `age`, `nik_sintetis` (sengaja tidak valid).
- **Kontak dan alamat:** `email`, `phone` (placeholder tidak valid), `street_address`, `city`, `province`, `postal_code` (tidak diverifikasi).
- **Pendidikan dan keluarga:** `occupation`, `education`, `marital_status`, `spouse_name`, `children_count`, `birth_order`, `siblings_total_including_self`, `father_name`, `mother_name`, `dream`.
- **Akun dan preferensi:** `username` (demo), `account_status`, `registered_at`, `email_verified`, `preferred_language`, `timezone`, `preferred_contact_channel`, `marketing_opt_in`, `interests`, `bio`.
- **Demo toko:** `company_name`, `years_experience`, `customer_segment`, `favorite_category`, `preferred_payment_method`, `preferred_shipping_method`. Metode pembayaran dan pengiriman hanya label simulasi.

`spouse_name` hanya diisi jika status menikah. `children_count` untuk status belum menikah bernilai nol. `siblings_total_including_self` menghitung jumlah anak dalam keluarga termasuk orang tersebut; `birth_order` berada dalam rentang itu.

Generator menjaga konsistensi dasar: usia cocok dengan tanggal lahir, pengalaman kerja tidak melebihi usia kerja yang mungkin, pendidikan dibatasi menurut usia, perusahaan kosong untuk mahasiswa, dan akun `pending` belum terverifikasi. Untuk minta masukan atau kolom baru, gunakan [form saran GitHub](https://github.com/aphriellart/data-uji-id/issues/new/choose). Jangan kirim data pribadi nyata.

### Pakai sebagai library

```python
from data_uji_id import generate_records

records = generate_records(count=3, seed=42, fields=["id", "name", "city"])
```

Semua nilai dibuat untuk mengisi tampilan dan alur aplikasi. Generator ini tidak memvalidasi KTP/NIK, alamat, nomor telepon, atau identitas. Hindari memakai keluaran ini untuk keputusan nyata.

## English

Data Uji ID generates synthetic Indonesian-style records for demos, UI testing, and local development. It uses only the Python standard library. Email addresses use the reserved `.invalid` domain, phone values use `+62-TEST-...`, and `nik_sintetis` has an invalid `000000` region prefix. These values are deliberately invalid. Payment and shipping methods are simulation labels only; no bank or card numbers are generated. Never use this output to contact, identify, validate, or make real-world decisions about people. City and province names are examples; addresses and postal codes are not verified.

Try the [browser demo](https://aphriellart.github.io/data-uji-id/). It runs locally in your browser and does not send generated records to a server.

```bash
python3 data-uji-id.py --count 5 --seed 42
python3 data-uji-id.py --count 20 --format csv --output data.csv
python3 data-uji-id.py --count 10 --group profil --format json
```

## Kontribusi / Contributing

Silakan ajukan issue atau pull request. Mohon jangan menambahkan data pribadi nyata atau membuat identifier/kontak yang dapat dipakai untuk mengidentifikasi atau menghubungi orang sungguhan.

## Lisensi / License

MIT. See [LICENSE](LICENSE).
