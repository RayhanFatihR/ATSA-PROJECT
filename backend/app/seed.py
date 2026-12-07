
from app.core.database import SessionLocal
from app.models import WasteCategory, Level, DailyTip


# ==========================================
# 1. DATA KATEGORI SAMPAH
# ==========================================

categories = [
    {
        "code": "ORGANIC",
        "name": "Organik",
        "bin_color": "Hijau",
        "bin_type": "Organik",
        "examples": "Sisa makanan, daun kering, kulit buah",
        "how_to_sort": "Pisahkan sampah organik dari plastik dan bahan anorganik. Sampah dapat diolah menjadi kompos.",
        "fun_fact": "Sampah organik dapat diolah menjadi pupuk kompos.",
        "color_hex": "#16A34A",
    },
    {
        "code": "PLASTIC",
        "name": "Plastik",
        "bin_color": "Kuning",
        "bin_type": "Anorganik",
        "examples": "Botol plastik, kemasan makanan, gelas plastik",
        "how_to_sort": "Kosongkan isi kemasan, bilas jika diperlukan, lalu pisahkan berdasarkan jenis plastik.",
        "fun_fact": "Botol plastik tertentu dapat didaur ulang menjadi produk baru.",
        "color_hex": "#EAB308",
    },
    {
        "code": "PAPER",
        "name": "Kertas",
        "bin_color": "Biru",
        "bin_type": "Anorganik",
        "examples": "Kardus, koran, kertas bekas",
        "how_to_sort": "Pisahkan kertas dari sampah basah dan minyak agar kualitas daur ulang tetap baik.",
        "fun_fact": "Kertas bekas dapat diolah kembali menjadi kertas daur ulang.",
        "color_hex": "#2563EB",
    },
    {
        "code": "GLASS",
        "name": "Kaca",
        "bin_color": "Putih",
        "bin_type": "Anorganik",
        "examples": "Botol kaca, toples kaca, pecahan kaca",
        "how_to_sort": "Pisahkan kaca dari sampah lainnya. Bungkus pecahan kaca dengan aman sebelum dibuang.",
        "fun_fact": "Kaca dapat didaur ulang tanpa kehilangan kualitas materialnya.",
        "color_hex": "#F3F4F6",
    },
    {
        "code": "METAL",
        "name": "Logam",
        "bin_color": "Abu-abu",
        "bin_type": "Anorganik",
        "examples": "Kaleng minuman, kaleng makanan, besi",
        "how_to_sort": "Pisahkan kaleng dan logam dari sampah lainnya. Bersihkan sisa makanan jika memungkinkan.",
        "fun_fact": "Aluminium dapat didaur ulang berulang kali.",
        "color_hex": "#6B7280",
    },
    {
        "code": "RESIDUAL",
        "name": "Residu",
        "bin_color": "Hitam",
        "bin_type": "Residu",
        "examples": "Popok sekali pakai, tisu kotor, puntung rokok",
        "how_to_sort": "Pisahkan sampah yang tidak dapat didaur ulang melalui fasilitas yang tersedia.",
        "fun_fact": "Mengurangi sampah residu membantu mengurangi beban tempat pemrosesan akhir.",
        "color_hex": "#374151",
    },
]


# ==========================================
# 2. DATA LEVEL PENGGUNA
# ==========================================

levels = [
    {
        "name": "Pemula Hijau",
        "min_points": 0,
    },
    {
        "name": "Sahabat Bumi",
        "min_points": 100,
    },
    {
        "name": "Pejuang Lingkungan",
        "min_points": 300,
    },
    {
        "name": "Pahlawan Bumi",
        "min_points": 600,
    },
    {
        "name": "Legenda Lingkungan",
        "min_points": 1000,
    },
]


# ==========================================
# 3. DATA TIPS HARIAN
# ==========================================

daily_tips = [
    "Pisahkan sampah organik dan anorganik sebelum membuangnya.",
    "Gunakan botol minum yang dapat dipakai berulang kali.",
    "Kurangi penggunaan kantong plastik sekali pakai.",
    "Bersihkan kemasan plastik sebelum memasukkannya ke tempat daur ulang.",
    "Manfaatkan sisa makanan dan daun kering untuk membuat kompos.",
    "Gunakan kedua sisi kertas untuk mengurangi pemborosan.",
    "Pilah botol kaca dan kaleng agar mudah didaur ulang.",
    "Bawa tas belanja sendiri ketika pergi ke pasar.",
    "Hindari membuang baterai bekas bersama sampah rumah tangga biasa.",
    "Mulai kebiasaan memilah sampah dari rumah.",
]


# ==========================================
# 4. FUNGSI SEED DATABASE
# ==========================================

def seed_database():
    db = SessionLocal()

    try:
        # Seed kategori sampah
        for data in categories:
            existing = db.query(WasteCategory).filter_by(
                code=data["code"]
            ).first()

            if not existing:
                db.add(WasteCategory(**data))

        # Seed level pengguna
        for data in levels:
            existing = db.query(Level).filter_by(
                min_points=data["min_points"]
            ).first()

            if not existing:
                db.add(Level(**data))

        # Seed tips harian
        for content in daily_tips:
            existing = db.query(DailyTip).filter_by(
                content=content
            ).first()

            if not existing:
                db.add(DailyTip(
                    content=content,
                    is_active=True
                ))

        # Simpan seluruh perubahan
        db.commit()

        print("================================")
        print("ATSA DATABASE SEEDING BERHASIL")
        print("================================")
        print("Kategori sampah :", db.query(WasteCategory).count())
        print("Level pengguna  :", db.query(Level).count())
        print("Tips harian     :", db.query(DailyTip).count())
        print("================================")

    except Exception as e:
        db.rollback()
        print("SEEDING GAGAL:", e)

    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
