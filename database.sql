-- Tabel Jenis Barang
CREATE TABLE jenis_barang (
    id_jenis INT AUTO_INCREMENT PRIMARY KEY,
    nama_jenis VARCHAR(100) NOT NULL
);

-- Tabel Merek
CREATE TABLE merek (
    id_merek INT AUTO_INCREMENT PRIMARY KEY,
    nama_merek VARCHAR(100) NOT NULL
);

-- Tabel Satuan
CREATE TABLE satuan (
    id_satuan INT AUTO_INCREMENT PRIMARY KEY,
    nama_satuan VARCHAR(50) NOT NULL
);

-- Tabel Supplier
CREATE TABLE supplier (
    id_supplier INT AUTO_INCREMENT PRIMARY KEY,
    nama_supplier VARCHAR(150) NOT NULL,
    alamat TEXT,
    telp VARCHAR(20)
);

-- Tabel Barang
CREATE TABLE barang (
    id_barang INT AUTO_INCREMENT PRIMARY KEY,
    nama_barang VARCHAR(255) NOT NULL,
    id_jenis INT,
    id_merek INT,
    id_satuan INT,
    harga_jual DECIMAL(15, 2) DEFAULT 0,
    FOREIGN KEY (id_jenis) REFERENCES jenis_barang(id_jenis) ON DELETE SET NULL,
    FOREIGN KEY (id_merek) REFERENCES merek(id_merek) ON DELETE SET NULL,
    FOREIGN KEY (id_satuan) REFERENCES satuan(id_satuan) ON DELETE SET NULL
);



-- Tabel Saldo Stok (Real-time)
CREATE TABLE stok (
    id_barang INT PRIMARY KEY,
    jumlah_stok INT DEFAULT 0,
    last_update DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (id_barang) REFERENCES barang(id_barang) ON DELETE CASCADE
);

-- Tabel Header Barang Masuk
CREATE TABLE barang_masuk (
    id_masuk INT AUTO_INCREMENT PRIMARY KEY,
    id_supplier INT,
    tgl_masuk DATETIME DEFAULT CURRENT_TIMESTAMP,
    total_item INT DEFAULT 0,
    total_biaya DECIMAL(15, 2) DEFAULT 0,
    FOREIGN KEY (id_supplier) REFERENCES supplier(id_supplier) ON DELETE SET NULL
);

-- Tabel Detail Item Barang Masuk
CREATE TABLE item_barang_masuk (
    id_item_masuk INT AUTO_INCREMENT PRIMARY KEY,
    id_masuk INT,
    id_barang INT,
    jumlah INT NOT NULL,
    harga_beli DECIMAL(15, 2) NOT NULL,
    FOREIGN KEY (id_masuk) REFERENCES barang_masuk(id_masuk) ON DELETE CASCADE,
    FOREIGN KEY (id_barang) REFERENCES barang(id_barang) ON DELETE CASCADE
);




-- Tabel Header Penjualan
CREATE TABLE penjualan (
    id_penjualan INT AUTO_INCREMENT PRIMARY KEY,
    tgl_transaksi DATETIME DEFAULT CURRENT_TIMESTAMP,
    total_item INT DEFAULT 0,
    total_harga DECIMAL(15, 2) DEFAULT 0
);

-- Tabel Detail Item Penjualan
CREATE TABLE item_penjualan (
    id_item_penjualan INT AUTO_INCREMENT PRIMARY KEY,
    id_penjualan INT,
    id_barang INT,
    jumlah INT NOT NULL,
    harga_jual_saat_ini DECIMAL(15, 2) NOT NULL,
    FOREIGN KEY (id_penjualan) REFERENCES penjualan(id_penjualan) ON DELETE CASCADE,
    FOREIGN KEY (id_barang) REFERENCES barang(id_barang) ON DELETE CASCADE
);