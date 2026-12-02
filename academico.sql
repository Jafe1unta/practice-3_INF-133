-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: localhost
-- Generation Time: Dec 02, 2026 at 03:44 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `academico`
--

-- --------------------------------------------------------

--
-- Table structure for table `carreras`
--

CREATE TABLE `carreras` (
  `id` int(11) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `descripcion` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `carreras`
--

INSERT INTO `carreras` (`id`, `nombre`, `descripcion`) VALUES
(1, 'Fisica', 'carrera enfocada en los estudios fisicos'),
(2, 'Quimica', 'Carrera enfocada en el estudio de los compuestos'),
(3, 'Matematica', 'Carrera enfocada en el estudio de demostraciones por medios analiticos');

-- --------------------------------------------------------

--
-- Table structure for table `estudiantes`
--

CREATE TABLE `estudiantes` (
  `id` int(11) NOT NULL,
  `nombre` varchar(80) NOT NULL,
  `apellido` varchar(80) NOT NULL,
  `correo` varchar(120) NOT NULL,
  `carrera_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `estudiantes`
--

INSERT INTO `estudiantes` (`id`, `nombre`, `apellido`, `correo`, `carrera_id`) VALUES
(1, 'Juan', 'Perez', 'juan321@gmail.com', 3),
(2, 'Maria', 'Hernandez', 'mariappf@gmail.com', 3),
(3, 'Jose', 'Marquez', 'Jose123@gmail.com', 3),
(4, 'Norma', 'Flores', 'florecita@gmail.com', 3),
(5, 'Matias', 'Montero', 'MontiMa@gmail.com', 3),
(6, 'Samuel', 'Cartagena', 'Samu@gmail.com', 3),
(7, 'Alberto', 'Rocabado', 'Albert@gmail.com', 1),
(8, 'Cristaldo', 'Limachi', 'Cris@gmail.com', 1),
(9, 'Isabel', 'Contreras', 'Isabella@gmail.com', 1),
(10, 'Daniela', 'Montenegro', 'Dani@gmail.com', 1),
(11, 'Fernando', 'Tola', 'Fer@gmail.com', 2),
(12, 'Fernanda', 'Gonzales', 'Ferny@mgail.com', 2),
(13, 'Pedro', 'Orihuela', 'Peter@gmail.com', 2),
(14, 'Pablo', 'Maldacena', 'Pablito@gmail.com', 2),
(15, 'Luz', 'Hurtado', 'Lucy@gmail.com', 2);

-- --------------------------------------------------------

--
-- Table structure for table `usuarios`
--

CREATE TABLE `usuarios` (
  `id` int(11) NOT NULL,
  `username` varchar(50) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `rol` enum('admin','editor') NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `usuarios`
--

INSERT INTO `usuarios` (`id`, `username`, `password_hash`, `rol`) VALUES
(1, 'admin', 'scrypt:32768:8:1$ByQ58brXmFKf61Hz$62fcb4224103de051509f264607bc9ba4579bbe815a755fa5867c2445da845f6c62798340398c94d56ef234c1b60576b4e7ac768bb6410a401ffee3e2f3c6aad', 'admin'),
(2, 'editor', 'scrypt:32768:8:1$gfTWgY0PlfJhLm7b$e395af2404bf4bf23dc0c44e0242174e8e13e7fe4a9a24b5a470a8f2f76ebcfd7ee4007a8e0fe75bb01298f852edbbee20bbfd78f5e4abb5e1cb2b5e368e2186', 'editor');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `carreras`
--
ALTER TABLE `carreras`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `nombre` (`nombre`);

--
-- Indexes for table `estudiantes`
--
ALTER TABLE `estudiantes`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `correo` (`correo`),
  ADD KEY `carrera_id` (`carrera_id`);

--
-- Indexes for table `usuarios`
--
ALTER TABLE `usuarios`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `carreras`
--
ALTER TABLE `carreras`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `estudiantes`
--
ALTER TABLE `estudiantes`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=18;

--
-- AUTO_INCREMENT for table `usuarios`
--
ALTER TABLE `usuarios`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `estudiantes`
--
ALTER TABLE `estudiantes`
  ADD CONSTRAINT `estudiantes_ibfk_1` FOREIGN KEY (`carrera_id`) REFERENCES `carreras` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
