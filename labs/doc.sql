CREATE TABLE karyawan (
    -- 1. Angka & ID
    id SERIAL PRIMARY KEY,                        -- Auto-increment integer (bisa juga GENERATED ALWAYS AS IDENTITY)
    kode_unik UUID DEFAULT gen_random_uuid(),     -- ID unik global (UUID)
    usia SMALLINT,                                -- Angka bulat kecil (-32.768 s/d 32.767)
    jumlah_proyek INTEGER DEFAULT 0,              -- Angka bulat standar
    gaji_pokok NUMERIC(12, 2) NOT NULL,           -- Angka desimal presisi tinggi (ideal untuk uang)

    -- 2. Teks / Karakter
    nama_lengkap VARCHAR(100) NOT NULL,           -- Teks dengan batas maksimal karakter
    kode_cabang CHAR(5),                          -- Teks dengan panjang tetap (misal: 'JKT01')
    catatan TEXT,                                 -- Teks panjang tanpa batas spesifik

    -- 3. Boolean (Benar / Salah)
    is_aktif BOOLEAN DEFAULT TRUE,                -- Nilai TRUE atau FALSE

    -- 4. Tanggal & Waktu
    tanggal_lahir DATE,                           -- Hanya tanggal (YYYY-MM-DD)
    jam_masuk TIME,                               -- Hanya waktu (HH:MM:SS)
    dibuat_pada TIMESTAMP DEFAULT CURRENT_TIMESTAMP, -- Tanggal & waktu tanpa zona waktu
    diperbarui_pada TIMESTAMPTZ,                  -- Tanggal & waktu dengan zona waktu (disarankan untuk aplikasi modern)

    -- 5. Tipe Data Khusus PostgreSQL
    keahlian TEXT[],                              -- Array (daftar teks, misal: '{"SQL", "Python"}')
    profil_tambahan JSONB,                        -- Data JSON terstruktur & terindeks (sangat cepat untuk query)
    alamat_ip INET                                -- Alamat IPv4 atau IPv6
);

CREATE TABLE {POSTGRES_SCHEMA}.users (
    user_id SERIAL PRIMARY KEY,
    role_id INT NOT NULL REFERENCES {POSTGRES_SCHEMA}.roles(role_id) ON DELETE RESTRICT, -- [SET NULL | CASCADE | RESTRICT]
    email VARCHAR(255) NOT NULL,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    deleted_at TIMESTAMP NULL
);


---

-- 1. Single-Column Index (B-Tree - Default)
-- Mempercepat pencarian/filter berdasarkan satu kolom (misal: WHERE nama_lengkap = 'Budi')
CREATE INDEX idx_karyawan_nama ON karyawan (nama_lengkap);

-- 2. Unique Index
-- Memastikan nilai unik sekaligus mempercepat pencarian (misal: kode_unik)
CREATE UNIQUE INDEX idx_karyawan_kode_unik ON karyawan (kode_unik);

-- 3. Composite / Multi-Column Index
-- Mempercepat query yang memfilter beberapa kolom sekaligus (urutan kolom sangat berpengaruh)
CREATE INDEX idx_karyawan_cabang_aktif ON karyawan (kode_cabang, is_aktif);

-- 4. Partial Index (Indeks Bersyarat)
-- Menghemat ruang penyimpanan karena hanya mengindeks baris yang memenuhi kondisi tertentu
CREATE INDEX idx_karyawan_aktif_saja ON karyawan (nama_lengkap)
WHERE is_aktif = TRUE;

-- 5. GIN Index (Generalized Inverted Index)
-- Wajib digunakan untuk mempercepat pencarian di dalam tipe data JSONB atau Array (TEXT[])
CREATE INDEX idx_karyawan_keahlian ON karyawan USING GIN (keahlian);
CREATE INDEX idx_karyawan_profil_json ON karyawan USING GIN (profil_tambahan);

-- 6. Expression / Functional Index
-- Mempercepat pencarian yang menggunakan fungsi (misal: pencarian nama tidak sensitif huruf besar/kecil)
CREATE INDEX idx_karyawan_nama_lower ON karyawan (LOWER(nama_lengkap));


SELECT indexname, indexdef 
FROM pg_indexes 
WHERE tablename = 'nama_tabel';

