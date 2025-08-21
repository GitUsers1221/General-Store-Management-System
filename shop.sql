-- MySQL dump 10.13  Distrib 8.0.40, for Win64 (x86_64)
--
-- Host: localhost    Database: shop
-- ------------------------------------------------------
-- Server version	8.0.40

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `firm`
--

DROP TABLE IF EXISTS `firm`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `firm` (
  `FID` int NOT NULL,
  `FIRM_NAME` varchar(30) DEFAULT NULL,
  PRIMARY KEY (`FID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `firm`
--

LOCK TABLES `firm` WRITE;
/*!40000 ALTER TABLE `firm` DISABLE KEYS */;
INSERT INTO `firm` VALUES (173211,'NESTLE CORP.'),(173212,'PARLE PRODUCTS'),(173213,'UNILIVER CORP.'),(173214,'CADBURY.'),(173215,'LK ENTERPRISES');
/*!40000 ALTER TABLE `firm` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `inventory`
--

DROP TABLE IF EXISTS `inventory`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `inventory` (
  `ITEM_CODE` int NOT NULL,
  `ITEM` varchar(30) DEFAULT NULL,
  `QUANTITY` int DEFAULT NULL,
  `CATEGORY` varchar(30) DEFAULT NULL,
  PRIMARY KEY (`ITEM_CODE`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `inventory`
--

LOCK TABLES `inventory` WRITE;
/*!40000 ALTER TABLE `inventory` DISABLE KEYS */;
INSERT INTO `inventory` VALUES (101,'Maggi',50,'NOODLE'),(102,'Parle-G',40,'BISCUIT'),(103,'AXE CHOCOLATE',3,'DEODRANT'),(104,'5 Star',100,'CHOCOLATE');
/*!40000 ALTER TABLE `inventory` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `purchase`
--

DROP TABLE IF EXISTS `purchase`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `purchase` (
  `INVOICE_NO` int NOT NULL,
  `DATE` date DEFAULT NULL,
  `FID` int DEFAULT NULL,
  `FIRM_NAME` varchar(30) DEFAULT NULL,
  `ITEM` varchar(30) DEFAULT NULL,
  `ITEM_CODE` int DEFAULT NULL,
  `CATEGORY` varchar(30) DEFAULT NULL,
  `QUANTITY` int DEFAULT NULL,
  `AMOUNT` decimal(6,2) DEFAULT NULL,
  `TOTAL_AMOUNT` decimal(10,2) DEFAULT NULL,
  PRIMARY KEY (`INVOICE_NO`),
  KEY `FID` (`FID`),
  KEY `ITEM_CODE` (`ITEM_CODE`),
  CONSTRAINT `purchase_ibfk_1` FOREIGN KEY (`FID`) REFERENCES `firm` (`FID`),
  CONSTRAINT `purchase_ibfk_2` FOREIGN KEY (`ITEM_CODE`) REFERENCES `inventory` (`ITEM_CODE`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `purchase`
--

LOCK TABLES `purchase` WRITE;
/*!40000 ALTER TABLE `purchase` DISABLE KEYS */;
INSERT INTO `purchase` VALUES (2883,'2020-03-10',173211,'NESTLE CORP.','Maggi',101,'NOODLE',20,10.00,200.00),(2885,'2020-03-10',173212,'PARLE PRODUCTS','Parle-G',102,'BISCUIT',10,3.50,35.00);
/*!40000 ALTER TABLE `purchase` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `sales`
--

DROP TABLE IF EXISTS `sales`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `sales` (
  `INVOICE_NO` int NOT NULL,
  `DATE` date DEFAULT NULL,
  `FID` int DEFAULT NULL,
  `FIRM_NAME` varchar(30) DEFAULT NULL,
  `ITEM` varchar(30) DEFAULT NULL,
  `ITEM_CODE` int DEFAULT NULL,
  `CATEGORY` varchar(30) DEFAULT NULL,
  `QUANTITY` int DEFAULT NULL,
  `AMOUNT` decimal(6,2) DEFAULT NULL,
  `TOTAL_AMOUNT` decimal(10,2) DEFAULT NULL,
  PRIMARY KEY (`INVOICE_NO`),
  KEY `FID` (`FID`),
  KEY `ITEM_CODE` (`ITEM_CODE`),
  CONSTRAINT `sales_ibfk_1` FOREIGN KEY (`FID`) REFERENCES `firm` (`FID`),
  CONSTRAINT `sales_ibfk_2` FOREIGN KEY (`ITEM_CODE`) REFERENCES `inventory` (`ITEM_CODE`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `sales`
--

LOCK TABLES `sales` WRITE;
/*!40000 ALTER TABLE `sales` DISABLE KEYS */;
INSERT INTO `sales` VALUES (2881,'2020-03-10',173215,'LK ENTERPRISES','Maggi',101,'NOODLE',30,15.00,450.00),(2885,'2020-03-15',173215,'LK ENTERPRISES','Maggi',101,'NOODLE',15,20.00,300.00);
/*!40000 ALTER TABLE `sales` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-08-21 21:24:11
