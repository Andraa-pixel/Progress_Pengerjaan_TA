-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Waktu pembuatan: 11 Feb 2026 pada 18.38
-- Versi server: 10.4.32-MariaDB
-- Versi PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `db_gudang_chandra`
--

-- --------------------------------------------------------

--
-- Struktur dari tabel `tbl_activity_chandra`
--

CREATE TABLE `tbl_activity_chandra` (
  `id_activity_chandra` int(11) NOT NULL,
  `id_user_chandra` int(11) DEFAULT NULL,
  `username_chandra` varchar(100) DEFAULT NULL,
  `status` varchar(20) DEFAULT NULL,
  `waktu_login` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `tbl_activity_chandra`
--

INSERT INTO `tbl_activity_chandra` (`id_activity_chandra`, `id_user_chandra`, `username_chandra`, `status`, `waktu_login`) VALUES
(1, 7, 'raffa', 'SUCCESS', '2026-02-08 11:14:20'),
(2, 1, 'chandra', 'SUCCESS', '2026-02-08 11:29:44'),
(3, 7, 'raffa', 'SUCCESS', '2026-02-08 11:30:24'),
(4, 1, 'chandra', 'SUCCESS', '2026-02-08 11:42:23'),
(5, 7, 'raffa', 'SUCCESS', '2026-02-08 11:51:16'),
(6, 7, 'raffa', 'SUCCESS', '2026-02-08 11:53:49'),
(7, 1, 'chandra', 'SUCCESS', '2026-02-08 11:54:04'),
(8, 1, 'chandra', 'SUCCESS', '2026-02-08 11:57:50'),
(9, 1, 'chandra', 'SUCCESS', '2026-02-08 12:05:56'),
(10, 7, 'raffa', 'SUCCESS', '2026-02-08 12:15:50'),
(11, 1, 'chandra', 'SUCCESS', '2026-02-08 12:38:07'),
(12, 7, 'raffa', 'SUCCESS', '2026-02-08 12:42:56'),
(13, 1, 'chandra', 'SUCCESS', '2026-02-08 12:43:08'),
(14, 7, 'raffa', 'SUCCESS', '2026-02-08 12:47:24'),
(15, 1, 'chandra', 'SUCCESS', '2026-02-08 12:48:19'),
(16, 1, 'chandra', 'SUCCESS', '2026-02-11 10:46:19'),
(17, 1, 'chandra', 'SUCCESS', '2026-02-11 15:10:46'),
(18, 1, 'chandra', 'SUCCESS', '2026-02-11 15:22:25'),
(19, 1, 'chandra', 'SUCCESS', '2026-02-11 15:30:48'),
(20, 1, 'chandra', 'SUCCESS', '2026-02-11 15:41:40'),
(21, 1, 'chandra', 'SUCCESS', '2026-02-11 15:48:06'),
(22, 1, 'chandra', 'SUCCESS', '2026-02-11 15:58:10'),
(23, 1, 'chandra', 'SUCCESS', '2026-02-11 16:08:17'),
(24, 1, 'chandra', 'SUCCESS', '2026-02-11 16:29:24'),
(25, 1, 'chandra', 'SUCCESS', '2026-02-11 19:36:39'),
(26, 1, 'chandra', 'SUCCESS', '2026-02-11 21:57:03'),
(27, 1, 'chandra', 'SUCCESS', '2026-02-11 22:00:55'),
(28, 1, 'chandra', 'SUCCESS', '2026-02-11 22:26:48'),
(29, 9, 'hanif', 'SUCCESS', '2026-02-11 23:06:16'),
(30, 1, 'chandra', 'SUCCESS', '2026-02-11 23:16:12'),
(31, 1, 'chandra', 'SUCCESS', '2026-02-11 23:16:45'),
(32, 9, 'hanif', 'SUCCESS', '2026-02-11 23:17:36'),
(33, 1, 'chandra', 'SUCCESS', '2026-02-11 23:22:45'),
(34, 9, 'hanif', 'SUCCESS', '2026-02-11 23:24:55'),
(35, 1, 'chandra', 'SUCCESS', '2026-02-11 23:29:54'),
(36, 1, 'chandra', 'SUCCESS', '2026-02-12 00:05:59');

-- --------------------------------------------------------

--
-- Struktur dari tabel `tbl_barang_chandra`
--

CREATE TABLE `tbl_barang_chandra` (
  `id_barang_chandra` int(11) NOT NULL,
  `nama_barang_chandra` varchar(100) DEFAULT NULL,
  `barcode_chandra` varchar(50) DEFAULT NULL,
  `stok_chandra` int(11) DEFAULT 0,
  `jenis_barang_chandra` enum('makanan','minuman','pakaian','elektronik') NOT NULL,
  `status_barang_chandra` enum('AKTIF','NONAKTIF') DEFAULT 'AKTIF',
  `created_at_chandra` datetime DEFAULT current_timestamp(),
  `tanggal_chandra` date DEFAULT curdate()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `tbl_barang_chandra`
--

INSERT INTO `tbl_barang_chandra` (`id_barang_chandra`, `nama_barang_chandra`, `barcode_chandra`, `stok_chandra`, `jenis_barang_chandra`, `status_barang_chandra`, `created_at_chandra`, `tanggal_chandra`) VALUES
(8, 'Monde Snack Cheese', '8888166351127', 70, 'makanan', 'AKTIF', '2026-02-08 10:41:32', '2026-02-08'),
(13, 'Mi Goreng Aceh', '0089686043204', 50, 'makanan', 'AKTIF', '2026-02-11 11:01:32', '2026-02-11'),
(14, 'Le Mineral 1,5 L', '8996001600399', 50, 'minuman', 'AKTIF', '2026-02-11 18:17:52', '2026-02-11'),
(15, 'Barang 8996001610329', '8996001610329', 0, 'makanan', 'NONAKTIF', '2026-02-11 18:51:48', '2026-02-11');

-- --------------------------------------------------------

--
-- Struktur dari tabel `tbl_grafik_transaksi_chandra`
--

CREATE TABLE `tbl_grafik_transaksi_chandra` (
  `id_chandra` int(11) NOT NULL,
  `periode_chandra` enum('minggu','bulan','tahun') NOT NULL,
  `labels_chandra` text NOT NULL,
  `masuk_chandra` text NOT NULL,
  `keluar_chandra` text NOT NULL,
  `created_at_chandra` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Struktur dari tabel `tbl_login_activity`
--

CREATE TABLE `tbl_login_activity` (
  `id_activity` int(11) NOT NULL,
  `id_user_chandra` int(11) NOT NULL,
  `username_chandra` varchar(50) NOT NULL,
  `waktu_login` datetime DEFAULT current_timestamp(),
  `status` enum('SUCCESS','FAILED') NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `tbl_login_activity`
--

INSERT INTO `tbl_login_activity` (`id_activity`, `id_user_chandra`, `username_chandra`, `waktu_login`, `status`) VALUES
(1, 0, 'raffa', '2026-02-07 15:39:52', 'FAILED'),
(2, 1, 'chandra', '2026-02-07 15:39:56', 'SUCCESS'),
(3, 0, 'raffa', '2026-02-07 15:42:19', 'FAILED'),
(4, 1, 'chandra', '2026-02-07 15:42:22', 'SUCCESS'),
(5, 4, 'raffa', '2026-02-07 15:50:08', 'SUCCESS'),
(6, 1, 'chandra', '2026-02-07 15:50:25', 'SUCCESS'),
(7, 4, 'raffa', '2026-02-07 15:53:31', 'SUCCESS'),
(8, 0, 'chan', '2026-02-07 15:53:48', 'FAILED'),
(9, 1, 'chandra', '2026-02-07 15:53:52', 'SUCCESS'),
(10, 1, 'chandra', '2026-02-07 16:15:33', 'SUCCESS'),
(11, 8, 'hanif', '2026-02-07 21:05:16', 'SUCCESS'),
(12, 1, 'chandra', '2026-02-07 21:05:28', 'SUCCESS'),
(13, 1, 'chandra', '2026-02-07 22:20:12', 'SUCCESS'),
(14, 1, 'chandra', '2026-02-07 22:20:39', 'SUCCESS'),
(15, 1, 'chandra', '2026-02-08 00:00:54', 'SUCCESS'),
(16, 8, 'hanif', '2026-02-08 00:01:02', 'SUCCESS'),
(17, 7, 'raffa', '2026-02-08 00:01:15', 'SUCCESS'),
(18, 7, 'raffa', '2026-02-08 00:02:12', 'SUCCESS'),
(19, 1, 'chandra', '2026-02-08 00:02:29', 'SUCCESS'),
(20, 1, 'chandra', '2026-02-08 00:05:32', 'SUCCESS'),
(21, 1, 'chandra', '2026-02-08 00:09:26', 'SUCCESS'),
(22, 7, 'raffa', '2026-02-08 00:10:46', 'SUCCESS'),
(23, 1, 'chandra', '2026-02-08 00:10:56', 'SUCCESS'),
(24, 7, 'raffa', '2026-02-08 00:11:48', 'SUCCESS'),
(25, 1, 'chandra', '2026-02-08 00:11:59', 'SUCCESS'),
(26, 1, 'chandra', '2026-02-08 09:35:30', 'SUCCESS'),
(27, 1, 'chandra', '2026-02-08 10:43:24', 'SUCCESS');

-- --------------------------------------------------------

--
-- Struktur dari tabel `tbl_transaksi_chandra`
--

CREATE TABLE `tbl_transaksi_chandra` (
  `id_transaksi_chandra` int(11) NOT NULL,
  `id_barang_chandra` int(11) DEFAULT NULL,
  `jenis_chandra` varchar(10) DEFAULT NULL,
  `jumlah_chandra` int(11) DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `tanggal_chandra` date DEFAULT curdate()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `tbl_transaksi_chandra`
--

INSERT INTO `tbl_transaksi_chandra` (`id_transaksi_chandra`, `id_barang_chandra`, `jenis_chandra`, `jumlah_chandra`, `created_at`, `tanggal_chandra`) VALUES
(10, 8, 'MASUK', 50, '2026-02-07 14:32:41', '2026-02-07'),
(11, 8, 'KELUAR', 20, '2026-02-07 14:46:21', '2026-02-07'),
(12, 8, 'MASUK', 40, '2026-02-08 04:41:34', '2026-02-08'),
(13, 13, 'MASUK', 50, '2026-02-11 04:01:32', '2026-02-11'),
(14, 14, 'MASUK', 10, '2026-02-11 11:17:53', '2026-02-11'),
(15, 14, 'KELUAR', 5, '2026-02-11 11:22:25', '2026-02-11'),
(16, 14, 'KELUAR', 3, '2026-02-11 11:26:09', '2026-02-11'),
(17, 14, 'MASUK', 10, '2026-02-11 11:50:42', '2026-02-11'),
(18, 14, 'KELUAR', 2, '2026-02-11 12:16:51', '2026-02-11'),
(19, 14, 'KELUAR', 10, '2026-02-11 16:28:18', '2026-02-11'),
(20, 14, 'MASUK', 50, '2026-02-11 16:29:10', '2026-02-11');

-- --------------------------------------------------------

--
-- Struktur dari tabel `tbl_user_chandra`
--

CREATE TABLE `tbl_user_chandra` (
  `id_user_chandra` int(11) NOT NULL,
  `username_chandra` varchar(50) NOT NULL,
  `password_chandra` varchar(50) NOT NULL,
  `role_chandra` varchar(20) NOT NULL,
  `foto_chandra` varchar(255) DEFAULT 'default-avatar.png'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `tbl_user_chandra`
--

INSERT INTO `tbl_user_chandra` (`id_user_chandra`, `username_chandra`, `password_chandra`, `role_chandra`, `foto_chandra`) VALUES
(1, 'chandra', '123', 'admin', 'default-avatar.png'),
(7, 'raffa', '123', 'user', 'default-avatar.png'),
(9, 'hanif', '123', 'user', 'default-avatar.png');

--
-- Indexes for dumped tables
--

--
-- Indeks untuk tabel `tbl_activity_chandra`
--
ALTER TABLE `tbl_activity_chandra`
  ADD PRIMARY KEY (`id_activity_chandra`),
  ADD KEY `fk_activity_user` (`id_user_chandra`);

--
-- Indeks untuk tabel `tbl_barang_chandra`
--
ALTER TABLE `tbl_barang_chandra`
  ADD PRIMARY KEY (`id_barang_chandra`),
  ADD UNIQUE KEY `barcode_chandra` (`barcode_chandra`);

--
-- Indeks untuk tabel `tbl_grafik_transaksi_chandra`
--
ALTER TABLE `tbl_grafik_transaksi_chandra`
  ADD PRIMARY KEY (`id_chandra`);

--
-- Indeks untuk tabel `tbl_login_activity`
--
ALTER TABLE `tbl_login_activity`
  ADD PRIMARY KEY (`id_activity`);

--
-- Indeks untuk tabel `tbl_transaksi_chandra`
--
ALTER TABLE `tbl_transaksi_chandra`
  ADD PRIMARY KEY (`id_transaksi_chandra`),
  ADD KEY `id_barang_chandra` (`id_barang_chandra`);

--
-- Indeks untuk tabel `tbl_user_chandra`
--
ALTER TABLE `tbl_user_chandra`
  ADD PRIMARY KEY (`id_user_chandra`),
  ADD UNIQUE KEY `username_chandra` (`username_chandra`);

--
-- AUTO_INCREMENT untuk tabel yang dibuang
--

--
-- AUTO_INCREMENT untuk tabel `tbl_activity_chandra`
--
ALTER TABLE `tbl_activity_chandra`
  MODIFY `id_activity_chandra` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=37;

--
-- AUTO_INCREMENT untuk tabel `tbl_barang_chandra`
--
ALTER TABLE `tbl_barang_chandra`
  MODIFY `id_barang_chandra` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=16;

--
-- AUTO_INCREMENT untuk tabel `tbl_grafik_transaksi_chandra`
--
ALTER TABLE `tbl_grafik_transaksi_chandra`
  MODIFY `id_chandra` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT untuk tabel `tbl_login_activity`
--
ALTER TABLE `tbl_login_activity`
  MODIFY `id_activity` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=28;

--
-- AUTO_INCREMENT untuk tabel `tbl_transaksi_chandra`
--
ALTER TABLE `tbl_transaksi_chandra`
  MODIFY `id_transaksi_chandra` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=21;

--
-- AUTO_INCREMENT untuk tabel `tbl_user_chandra`
--
ALTER TABLE `tbl_user_chandra`
  MODIFY `id_user_chandra` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=10;

--
-- Ketidakleluasaan untuk tabel pelimpahan (Dumped Tables)
--

--
-- Ketidakleluasaan untuk tabel `tbl_activity_chandra`
--
ALTER TABLE `tbl_activity_chandra`
  ADD CONSTRAINT `fk_activity_user` FOREIGN KEY (`id_user_chandra`) REFERENCES `tbl_user_chandra` (`id_user_chandra`) ON DELETE CASCADE;

--
-- Ketidakleluasaan untuk tabel `tbl_transaksi_chandra`
--
ALTER TABLE `tbl_transaksi_chandra`
  ADD CONSTRAINT `tbl_transaksi_chandra_ibfk_1` FOREIGN KEY (`id_barang_chandra`) REFERENCES `tbl_barang_chandra` (`id_barang_chandra`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
