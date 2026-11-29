from sqlalchemy import text

from src.config import POSTGRES_SCHEMA, logger, session

# CREATE TABLE karyawan (
#     -- 1. Angka & ID
#     id SERIAL PRIMARY KEY,                        -- Auto-increment integer (bisa juga GENERATED ALWAYS AS IDENTITY)
#     kode_unik UUID DEFAULT gen_random_uuid(),     -- ID unik global (UUID)
#     usia SMALLINT,                                -- Angka bulat kecil (-32.768 s/d 32.767)
#     jumlah_proyek INTEGER DEFAULT 0,              -- Angka bulat standar
#     gaji_pokok NUMERIC(12, 2) NOT NULL,           -- Angka desimal presisi tinggi (ideal untuk uang)

#     -- 2. Teks / Karakter
#     nama_lengkap VARCHAR(100) NOT NULL,           -- Teks dengan batas maksimal karakter
#     kode_cabang CHAR(5),                          -- Teks dengan panjang tetap (misal: 'JKT01')
#     catatan TEXT,                                 -- Teks panjang tanpa batas spesifik

#     -- 3. Boolean (Benar / Salah)
#     is_aktif BOOLEAN DEFAULT TRUE,                -- Nilai TRUE atau FALSE

#     -- 4. Tanggal & Waktu
#     tanggal_lahir DATE,                           -- Hanya tanggal (YYYY-MM-DD)
#     jam_masuk TIME,                               -- Hanya waktu (HH:MM:SS)
#     dibuat_pada TIMESTAMP DEFAULT CURRENT_TIMESTAMP, -- Tanggal & waktu tanpa zona waktu
#     diperbarui_pada TIMESTAMPTZ,                  -- Tanggal & waktu dengan zona waktu (disarankan untuk aplikasi modern)

#     -- 5. Tipe Data Khusus PostgreSQL
#     keahlian TEXT[],                              -- Array (daftar teks, misal: '{"SQL", "Python"}')
#     profil_tambahan JSONB,                        -- Data JSON terstruktur & terindeks (sangat cepat untuk query)
#     alamat_ip INET                                -- Alamat IPv4 atau IPv6
# );

# ---

# -- 1. Single-Column Index (B-Tree - Default)
# -- Mempercepat pencarian/filter berdasarkan satu kolom (misal: WHERE nama_lengkap = 'Budi')
# CREATE INDEX idx_karyawan_nama ON karyawan (nama_lengkap);

# -- 2. Unique Index
# -- Memastikan nilai unik sekaligus mempercepat pencarian (misal: kode_unik)
# CREATE UNIQUE INDEX idx_karyawan_kode_unik ON karyawan (kode_unik);

# -- 3. Composite / Multi-Column Index
# -- Mempercepat query yang memfilter beberapa kolom sekaligus (urutan kolom sangat berpengaruh)
# CREATE INDEX idx_karyawan_cabang_aktif ON karyawan (kode_cabang, is_aktif);

# -- 4. Partial Index (Indeks Bersyarat)
# -- Menghemat ruang penyimpanan karena hanya mengindeks baris yang memenuhi kondisi tertentu
# CREATE INDEX idx_karyawan_aktif_saja ON karyawan (nama_lengkap)
# WHERE is_aktif = TRUE;

# -- 5. GIN Index (Generalized Inverted Index)
# -- Wajib digunakan untuk mempercepat pencarian di dalam tipe data JSONB atau Array (TEXT[])
# CREATE INDEX idx_karyawan_keahlian ON karyawan USING GIN (keahlian);
# CREATE INDEX idx_karyawan_profil_json ON karyawan USING GIN (profil_tambahan);

# -- 6. Expression / Functional Index
# -- Mempercepat pencarian yang menggunakan fungsi (misal: pencarian nama tidak sensitif huruf besar/kecil)
# CREATE INDEX idx_karyawan_nama_lower ON karyawan (LOWER(nama_lengkap));

# ---


def f():
    try:
        q = (
            session.execute(
                text(
                    """
                    SELECT schema_name
                    FROM information_schema.schemata
                    WHERE schema_name = :schema
                    """
                ),
                {"schema": POSTGRES_SCHEMA},
                # {"schema": "public"},
            )
            .mappings()
            .fetchone()
        )
        # if q:
        #     print(f"schema `{POSTGRES_SCHEMA}` already exists!")
        #     return

        session.execute(text(f"DROP SCHEMA {POSTGRES_SCHEMA}"))
        session.execute(text(f"CREATE SCHEMA {POSTGRES_SCHEMA}"))

        session.execute(
            text(
                f"""
                CREATE TABLE {POSTGRES_SCHEMA}.roles(
                    role_id SERIAL PRIMARY KEY NOT NULL
                    , name VARCHAR(25) NOT NULL
                    , created_at TIMESTAMP NOT NULL
                    , updated_at TIMESTAMP NOT NULL
                    , deleted_at TIMESTAMP
                )
                """
            )
        )
        session.execute(
            text(
                f"""
                CREATE UNIQUE INDEX idx_role_active ON {POSTGRES_SCHEMA}.roles (name)
                WHERE deleted_at IS NULL
                """
            )
        )
        # session.execute(
        #     text(
        #         f"""
        #         CREATE TABLE {POSTGRES_SCHEMA}gender(
        #             gender_id SERIAL PRIMARY KEY NOT NULL
        #             , name key index not null
        #             , created_at datetime
        #             , updated_at datetime
        #             , deleted_at datetime
        #         )
        #         """
        #     )
        # )
        # session.execute(
        #     text(
        #         f"""
        #         CREATE TABLE {POSTGRES_SCHEMA}users(
        #             user_id primary key not null
        #             , username primary key index not null
        #             , age int
        #             , gender fk
        #             , role fk
        #             , created_at datetime
        #             , updated_at datetime
        #             , deleted_at datetime
        #         )
        #         """
        #     )
        # )

        # session.execute(
        #     text(
        #         f"""
        #         CREATE TABLE {POSTGRES_SCHEMA}logs(
        #             ?
        #             , ?
        #             , ?
        #         )
        #         """
        #     )
        # )
        session.commit()
    except Exception:  # noqa: BLE001
        logger.exception("\nError 500 | Internal Server Error")


f()

# flow
# jika sudah ada schema maka end dengan msg schema sudah ada
# jika tidak ada schema buat schema dan table2 yang dibutuhkan
