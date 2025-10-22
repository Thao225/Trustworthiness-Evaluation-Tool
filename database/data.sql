-- Create database
CREATE DATABASE IF NOT EXISTS productdb CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;
USE productdb;

-- Table: product
DROP TABLE IF EXISTS product;
CREATE TABLE product (
  ProductID INT NOT NULL AUTO_INCREMENT,
  ProductName VARCHAR(200) NOT NULL,
  ProductImage TEXT,
  CurrentPrice DECIMAL(20,2),
  OriginalPrice DECIMAL(20,2),
  Sold INT,
  ProductRating DOUBLE,
  NumberOfReviews INT,
  url VARCHAR(200) NOT NULL,
  PRIMARY KEY (ProductID)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Table: analyzed_data
DROP TABLE IF EXISTS analyzed_data;
CREATE TABLE analyzed_data (
  IdData INT NOT NULL AUTO_INCREMENT,
  Content TEXT NOT NULL,
  CreationDate DATETIME DEFAULT NULL,
  Product_id_ad INT,
  PRIMARY KEY (IdData),
  KEY ProductID_idx (Product_id_ad),
  CONSTRAINT ProductID FOREIGN KEY (Product_id_ad) REFERENCES product(ProductID)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Table: trust_score
DROP TABLE IF EXISTS trust_score;
CREATE TABLE trust_score (
  IdScore INT NOT NULL AUTO_INCREMENT,
  score DOUBLE NOT NULL,
  ReviewTime DATETIME DEFAULT NULL,
  Product_id_ts INT,
  PRIMARY KEY (IdScore),
  KEY ProductID_idx (Product_id_ts),
  CONSTRAINT Product_id FOREIGN KEY (Product_id_ts) REFERENCES product(ProductID)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

