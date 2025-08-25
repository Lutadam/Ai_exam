-- MySQL dump 10.13  Distrib 8.0.42, for Win64 (x86_64)
--
-- Host: localhost    Database: exam_platform
-- ------------------------------------------------------
-- Server version	8.0.42

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `exam`
--

DROP TABLE IF EXISTS `exam`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `exam` (
  `ExamId` int NOT NULL AUTO_INCREMENT,
  `ModuleId` int DEFAULT NULL,
  `Title` varchar(255) DEFAULT NULL,
  `Description` text,
  `Duration` int DEFAULT NULL,
  `CreatedAt` datetime DEFAULT CURRENT_TIMESTAMP,
  `Status` varchar(45) DEFAULT NULL,
  PRIMARY KEY (`ExamId`),
  KEY `fk_exam_module` (`ModuleId`),
  CONSTRAINT `fk_exam_module` FOREIGN KEY (`ModuleId`) REFERENCES `module` (`ModuleId`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=26 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `exam`
--

LOCK TABLES `exam` WRITE;
/*!40000 ALTER TABLE `exam` DISABLE KEYS */;
INSERT INTO `exam` VALUES (5,2,'C Programming Midterm','Answer carefully to each questions',70,'2025-07-03 21:43:22','upcoming'),(14,7,'Basics of Java','Assessing the basics of Java OOP.',10,'2025-08-06 20:50:26','active'),(15,1,'Test Timer','Testing Timer',1,'2025-08-06 23:57:43','active'),(16,5,'Python Test 3','Test 3 for python class. Final test',30,'2025-08-07 13:34:00','active'),(17,1,'test database','answer all',30,'2025-08-12 17:08:56','active'),(18,5,'Python Programming Skills Assessment','This questionnaire is designed to evaluate your understanding of fundamental Python programming concepts. It covers basic coding, data structures, and problem-solving skills. Your responses will help assess your proficiency in writing Python code and applying core programming principles effectively.',20,'2025-08-14 22:53:26','active'),(19,2,'c programming','answer all',15,'2025-08-15 09:57:02','active'),(20,1,'database','testing',10,'2025-08-15 13:26:58','active'),(25,1,'database sim','Simultanious test',5,'2025-08-17 10:09:28','active');
/*!40000 ALTER TABLE `exam` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `module`
--

DROP TABLE IF EXISTS `module`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `module` (
  `ModuleId` int NOT NULL AUTO_INCREMENT,
  `ModuleName` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`ModuleId`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `module`
--

LOCK TABLES `module` WRITE;
/*!40000 ALTER TABLE `module` DISABLE KEYS */;
INSERT INTO `module` VALUES (1,'Database Module'),(2,'C Programming Module'),(4,'Risk Management'),(5,'Python Programming'),(7,'OOP Java Module');
/*!40000 ALTER TABLE `module` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `question`
--

DROP TABLE IF EXISTS `question`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `question` (
  `QuestionId` int NOT NULL AUTO_INCREMENT,
  `QuestionName` longtext NOT NULL,
  `QuestionMark` int DEFAULT NULL,
  `ModelAnswer` longtext,
  `ModuleId` int DEFAULT NULL,
  `ExamId` int DEFAULT NULL,
  PRIMARY KEY (`QuestionId`),
  KEY `ModuleToQuestion_idx` (`ModuleId`),
  KEY `ExamId` (`ExamId`),
  CONSTRAINT `	fk_question_module` FOREIGN KEY (`ModuleId`) REFERENCES `module` (`ModuleId`) ON DELETE SET NULL ON UPDATE CASCADE,
  CONSTRAINT `question_ibfk_1` FOREIGN KEY (`ExamId`) REFERENCES `exam` (`ExamId`)
) ENGINE=InnoDB AUTO_INCREMENT=119 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `question`
--

LOCK TABLES `question` WRITE;
/*!40000 ALTER TABLE `question` DISABLE KEYS */;
INSERT INTO `question` VALUES (80,'What is the difference between a class and an object in Java?',3,'In Java, a class is a blueprint or template for creating objects. It defines the structure (fields) and behavior (methods) that the objects created from the class will have.',7,14),(81,'What is encapsulation in Java and how is it achieved?',5,'Encapsulation is the OOP principle of bundling the data (variables) and methods that operate on the data into a single unit (a class), and restricting direct access to some of the object’s components.',7,14),(82,'What is a database?',2,'A database is an organized collection of data that is stored and managed electronically. It allows users to easily store, retrieve, update, and manage large amounts of information efficiently. Databases are used to keep data in a structured way, usually in tables, so that it can be accessed quickly and reliably by software applications.',1,15),(85,'What is OpenCV in python?',2,'OpenCV (Open Source Computer Vision Library) is a powerful open-source library used for computer vision and image processing tasks in Python, enabling developers to build sophisticated applications like facial recognition, object detection, and real-time video analysis',5,16),(86,'Explain the differences between a primary key and a foreign key in a relational database.',10,'A primary key is a column or set of columns in a table that uniquely identifies each row in that table. It must contain unique values and cannot have NULL values. A table can have only one primary key, although it can consist of multiple columns (composite key).\n\nA foreign key is a column or set of columns in one table that refers to the primary key in another table (or sometimes in the same table). It is used to establish and enforce a link between the data in the two tables. Foreign keys can have duplicate values and can contain NULLs, depending on constraints.',1,17),(87,'What is normalization in DBMS? Explain 1NF, 2NF, and 3NF with examples.',10,'Normalization is the process of organizing data in a database to reduce redundancy and improve data integrity. It involves decomposing tables into smaller, related tables while preserving data consistency.\n\nFirst Normal Form (1NF): A table is in 1NF if all its attributes contain only atomic (indivisible) values, and there are no repeating groups.\nExample:\nNon-1NF: Student table with multiple phone numbers in one field.\n1NF: Each phone number stored in a separate row.\n\nSecond Normal Form (2NF): A table is in 2NF if it is in 1NF and all non-key attributes are fully functionally dependent on the primary key (no partial dependency).\nExample:\nIn a table with composite key (StudentID, CourseID), the CourseName should not depend only on CourseID — move it to a separate Course table.\n\nThird Normal Form (3NF): A table is in 3NF if it is in 2NF and has no transitive dependency (non-key attributes do not depend on other non-key attributes).\nExample:\nIf Student table has (StudentID, DepartmentID, DepartmentName), remove DepartmentName to a Department table because it depends on DepartmentID, not directly on StudentID.',1,17),(96,'Write a Python function that takes a list of numbers and returns the sum of all even numbers in the list.',10,'def sum_even_numbers(numbers):\n    total = 0\n    for num in numbers:\n        if num % 2 == 0:\n            total += num\n    return total\n\n# Example usage\nnums = [1, 2, 3, 4, 5, 6]\nprint(sum_even_numbers(nums))  # Output: 12',5,18),(97,'Explain the difference between a list and a tuple in Python.',5,'',5,18),(98,'what is a data type?',2,'A data type is an attribute of data that defines the kind of value it holds and determines the operations that can be performed on it. It helps the computer system interpret the data correctly,',2,19),(99,'write a program to do the average 3 numbers input by the user?',10,'#include <stdio.h>\n\nint main() {\n    float num1, num2, num3, average;\n\n    // Prompt the user to enter three numbers\n    printf(\"Enter the first number: \");\n    scanf(\"%f\", &num1);\n\n    printf(\"Enter the second number: \");\n    scanf(\"%f\", &num2);\n\n    printf(\"Enter the third number: \");\n    scanf(\"%f\", &num3);\n\n    // Calculate the average\n    average = (num1 + num2 + num3) / 3;\n\n    // Display the result\n    printf(\"The average of the three numbers is: %.2f\\n\", average);\n\n    return 0;\n}\n',2,19),(100,'write a program to do the average 5 numbers input by the user?',10,'',2,19),(104,'what is 1nf?',10,'First Normal Form (1NF) ensures that the structure of a database table is organized in a way that makes it easier to manage and query.\n\nA relation is in first normal form if every attribute in that relation is single-valued attribute or it does not contain any composite or multi-valued attribute.\nIt is the first and essential step in to reduce redundancy, improve data integrity and reducing anomalies in relational database design.',1,20),(105,'what is 2nf?',10,'Second normal form (2NF) is a level of database normalization defined by English computer scientist Edgar F. Codd. A relation (or a table, in SQL) is in 2NF if it is in first normal form (1NF) and contains no partial dependencies.',1,20),(111,'What is the difference between call by value and call by reference in C?',6,'In call by value, a copy of the actual parameter is passed to the function. Changes made inside the function do not affect the original variable.\nIn call by reference, the address of the variable is passed, so changes made inside the function do affect the original variable.\n',2,5),(112,' Write a C program to check whether a number is prime or not.',10,'#include <stdio.h>\n\nint main() {\n    int num, i, flag = 0;\n    printf(\"Enter a number: \");\n    scanf(\"%d\", &num);\n\n    if (num <= 1) {\n        printf(\"Not a prime number.\");\n        return 0;\n    }\n\n    for (i = 2; i < num; i++) {\n        if (num % i == 0) {\n            flag = 1;\n            break;\n        }\n    }\n\n    if (flag == 0)\n        printf(\"Prime number.\");\n    else\n        printf(\"Not a prime number.\");\n\n    return 0;\n}',2,5),(113,'Explain the difference between struct and union in C with an example.',4,'In C, both struct and union are user-defined data types used to group different data types together.\n\nIn a struct, each member has its own memory location. The total size is the sum of all member sizes.\n\nIn a union, all members share the same memory location. The size is equal to the size of the largest member.',2,5),(118,'What is a Database Management System (DBMS)?',2,'A DBMS is software that allows users to create, manage, and manipulate databases. It provides an interface for interacting with the data stored in a database, ensuring data integrity, security, and efficient data retrieval.',1,25);
/*!40000 ALTER TABLE `question` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `studentanswer`
--

DROP TABLE IF EXISTS `studentanswer`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `studentanswer` (
  `StdAnswerId` int NOT NULL AUTO_INCREMENT,
  `StdAnswer` longtext,
  `Feedback` longtext,
  `Score` int DEFAULT NULL,
  `QuestionId` int DEFAULT NULL,
  `UserId` int DEFAULT NULL,
  `IsFinalized` tinyint DEFAULT '0',
  `ExamId` int DEFAULT NULL,
  `SecondFeedback` longtext,
  `SecondScore` int DEFAULT NULL,
  `NeedReview` tinyint DEFAULT NULL,
  PRIMARY KEY (`StdAnswerId`),
  KEY `fk_stdans_question_idx` (`QuestionId`),
  KEY `fk_stdans_user_idx` (`UserId`),
  KEY `fk_stdans_exam` (`ExamId`),
  CONSTRAINT `fk_stdans_exam` FOREIGN KEY (`ExamId`) REFERENCES `exam` (`ExamId`) ON DELETE CASCADE,
  CONSTRAINT `fk_stdans_question` FOREIGN KEY (`QuestionId`) REFERENCES `question` (`QuestionId`) ON DELETE SET NULL ON UPDATE CASCADE,
  CONSTRAINT `fk_stdans_user` FOREIGN KEY (`UserId`) REFERENCES `user` (`UserId`) ON DELETE SET NULL ON UPDATE CASCADE,
  CONSTRAINT `fk_user` FOREIGN KEY (`UserId`) REFERENCES `user` (`UserId`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=223 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `studentanswer`
--

LOCK TABLES `studentanswer` WRITE;
/*!40000 ALTER TABLE `studentanswer` DISABLE KEYS */;
INSERT INTO `studentanswer` VALUES (169,'Encapsulation means hiding data.\nWe do this by using private variables and giving get and set methods to access them.','The student\'s answer is close to the correct explanation of encapsulation, but it could be more specific and detailed. Here are a few suggestions for improvement:',4,81,4,1,14,NULL,NULL,NULL),(170,'A class is like a plan.\nAn object is something made from that plan.\nFor example, if \"Car\" is a class, then your car is an object.','No feedback.',2,80,4,1,14,NULL,NULL,NULL),(173,'A database is a place where we store information.\nIt helps us keep data safe and easy to find, like a digital notebook or a filing cabinet.','The student\'s answer is partially correct, but it lacks specific detail. A database is more than just a place to store information; it is an organized collection of data with the purpose of efficient retrieval and management. To improve their response, the student should include some details about the structure (tables, rows, columns) and benefits (data integrity, minimal redundancy, concurrent access) that databases provide.',1,82,4,1,15,NULL,NULL,NULL),(178,'OpenCV (Open Source Computer Vision Library) is a powerful, open-source library designed for computer vision and image processing tasks.','Your explanation is clear and concise, showing a good understanding of the concept of OpenCV in Python. The details about its usage for computer vision tasks are also mentioned, which makes it more relevant. Keep going!',2,85,4,1,16,NULL,NULL,NULL),(197,'So, a primary key is like the ID card of a table—it uniquely identifies each row. You can’t have duplicates or blanks in it. For example, in a Students table, student_id would be the primary key.\nA foreign key, on the other hand, is like a reference. It links one table to another by pointing to the primary key in that other table. So if you have an Enrollments table, it might have a student_id as a foreign key that connects back to the Students table.\n','The student\'s answer is quite clear, comprehensive, and correct. They have successfully explained the differences between a primary key and a foreign key using easy-to-understand examples. However, it would be beneficial if they could provide a brief explanation of how foreign keys maintain referential integrity for improved understanding.',9,86,4,1,17,'The student\'s answer is excellent and clearly explains the differences between primary and foreign keys using relatable examples. While the feedback from the previous AI is valid,  the student\'s response already implicitly touches upon referential integrity by mentioning how a foreign key \"connects\" tables. Adding an explicit mention might be beneficial, but it\'s not essential for a strong understanding of the concepts.',10,0),(198,'Normalization is basically cleaning up your database so it’s not messy or repetitive. It helps make sure data is stored efficiently and avoids weird issues like having the same info in multiple places.','The answer provides a general idea about normalization but lacks specific details and examples related to the First, Second, and Third Normal Form (1NF, 2NF, and 3NF). It would be helpful to include the definition of each form along with examples for better understanding.',4,87,4,1,17,'The student demonstrates a basic understanding of normalization as a process to organize data and reduce redundancy. However, the explanation lacks specific definitions and clear examples for 1NF, 2NF, and 3NF.  While the general concept is touched upon,  concrete illustrations are crucial for demonstrating comprehension of these forms.',6,0),(199,'def sum_even_numbers(numbers):\n    return sum(numbers)','The code checks for the evenness correctly and sums up the values properly, but it could be more readable by splitting the condition in two lines for better understanding. Also, you might want to check if the input is valid (a list), which has not been done here.',7,96,4,1,18,'The student\'s function does not correctly calculate the sum of even numbers. It simply uses the built-in `sum()` function, which adds all elements in the list regardless of whether they are even or odd.  The student needs to learn how to iterate through a list and apply a conditional statement to select only even numbers for summation.',4,0),(200,'A list is mutable, which means you can change, add, or remove elements after it is created.','You have a good understanding of the difference between lists and tuples, but there are some syntax errors in your explanation. Lists are mutable (meaning you can change them after they\'re created), while tuples are immutable (they cannot be changed once defined). This is how to define them: A list uses square brackets [] like [1, 2, 3], and a tuple uses parentheses () like (1, 2, 3).',3,97,4,1,18,'The student correctly identifies that a list is mutable while a tuple is immutable. However, the explanation lacks detail about how this difference manifests and doesn\'t provide examples of list and tuple syntax.  Encourage the student to elaborate on what \"changing, adding, or removing elements\" means in practice and to illustrate with concrete examples using square brackets for lists and parentheses for tuples.',4,0),(204,'first normalisation form','Great job! You accurately described what the First Normal Form (1NF) is and mentioned its purpose in database design. However, a slight improvement could be made by using more formal language and including the word \"form\" when referring to it as \"first normalisation form\". For example: \"First Normal Form (1NF) ensures that the structure of a database table is organized in a way that makes it easier to manage and query. In this normal form, every attribute in a relation must be single-valued or atomic.\"',8,104,4,1,20,'The student provides a clear and accurate definition of First Normal Form (1NF).  They correctly explain its purpose in database design, highlighting the importance of single-valued attributes. While the previous AI\'s feedback is helpful, the student\'s answer already demonstrates a good understanding of the concept.',9,0),(205,'Second normal form (2NF) is a level of database normalization defined by English computer scientist Edgar F. Codd. A relation (or a table, in SQL) is in 2NF if it is in first normal form (1NF) and contains no partial dependencies.','Excellent! The student\'s answer is correct, clear, and comprehensive. They accurately defined Second Normal Form (2NF) and provided the criteria for it by explaining that a relation (or table) must be in first normal form (1NF) and have no partial dependencies. Great job! Keep up the good work!',10,105,4,1,20,'The student\'s answer is perfectly accurate and well-explained.  It demonstrates a clear understanding of 2NF.',10,0),(210,'First normal form','The student has demonstrated a good understanding of First Normal Form (1NF) by correctly stating its definition and purpose, which include ensuring atomicity, reducing redundancy, improving data integrity, and preventing anomalies in relational database design. However, the answer could have been more detailed by explaining the importance of single-valued attributes, composite or multi-valued attributes, and how they contribute to the normal form\'s principles.',9,104,3,1,20,'The student demonstrates a good grasp of the concept of 1NF, correctly identifying its purpose and benefits. However,  the answer lacks depth in explaining the core principles of single-valued attributes, composite attributes, and multi-valued attributes. To achieve a higher score, the student needs to elaborate on how these concepts contribute to achieving 1NF and provide concrete examples to illustrate their understanding.',7,1),(211,'First normal form','The answer provided does not fully address the question. While First Normal Form (1NF) is a precursor to Second Normal Form (2NF), the student did not explain what 2NF actually is or its properties. It would be helpful for the student to learn more about database normalization and specifically the difference between 1NF and 2NF.',0,105,3,1,20,'While the student correctly identifies First Normal Form (1NF) as a prerequisite for Second Normal Form (2NF), their answer lacks a clear definition of 2NF and its defining characteristic – the absence of partial dependencies.  To improve, the student should research and explain what constitutes a partial dependency and how it differs from functional dependency. They should also elaborate on the benefits of achieving 2NF in database design.',0,1),(212,'First normal form','The answer provided does not fully address the question. While First Normal Form (1NF) is a precursor to Second Normal Form (2NF), the student did not explain what 2NF actually is or its properties. It would be helpful for the student to learn more about database normalization and specifically the difference between 1NF and 2NF.',0,105,3,1,20,'While the student correctly identifies First Normal Form (1NF) as a prerequisite for Second Normal Form (2NF), their answer lacks a clear definition of 2NF and its defining characteristic – the absence of partial dependencies.  To improve, the student should research and explain what constitutes a partial dependency and how it differs from functional dependency. They should also elaborate on the benefits of achieving 2NF in database design.',0,1),(213,'First normal form','The answer provided does not fully address the question. While First Normal Form (1NF) is a precursor to Second Normal Form (2NF), the student did not explain what 2NF actually is or its properties. It would be helpful for the student to learn more about database normalization and specifically the difference between 1NF and 2NF.',0,105,3,1,20,'While the student correctly identifies First Normal Form (1NF) as a prerequisite for Second Normal Form (2NF), their answer lacks a clear definition of 2NF and its defining characteristic – the absence of partial dependencies.  To improve, the student should research and explain what constitutes a partial dependency and how it differs from functional dependency. They should also elaborate on the benefits of achieving 2NF in database design.',0,1),(214,'First normal form','The student has demonstrated a good understanding of First Normal Form (1NF) by correctly stating its definition and purpose, which include ensuring atomicity, reducing redundancy, improving data integrity, and preventing anomalies in relational database design. However, the answer could have been more detailed by explaining the importance of single-valued attributes, composite or multi-valued attributes, and how they contribute to the normal form\'s principles.',9,104,3,1,20,'The student demonstrates a good grasp of the concept of 1NF, correctly identifying its purpose and benefits. However,  the answer lacks depth in explaining the core principles of single-valued attributes, composite attributes, and multi-valued attributes. To achieve a higher score, the student needs to elaborate on how these concepts contribute to achieving 1NF and provide concrete examples to illustrate their understanding.',7,1),(215,'First normal form','The student has demonstrated a good understanding of First Normal Form (1NF) by correctly stating its definition and purpose, which include ensuring atomicity, reducing redundancy, improving data integrity, and preventing anomalies in relational database design. However, the answer could have been more detailed by explaining the importance of single-valued attributes, composite or multi-valued attributes, and how they contribute to the normal form\'s principles.',9,104,3,1,20,'The student demonstrates a good grasp of the concept of 1NF, correctly identifying its purpose and benefits. However,  the answer lacks depth in explaining the core principles of single-valued attributes, composite attributes, and multi-valued attributes. To achieve a higher score, the student needs to elaborate on how these concepts contribute to achieving 1NF and provide concrete examples to illustrate their understanding.',7,1),(216,'First normal form','The student has demonstrated a good understanding of First Normal Form (1NF) by correctly stating its definition and purpose, which include ensuring atomicity, reducing redundancy, improving data integrity, and preventing anomalies in relational database design. However, the answer could have been more detailed by explaining the importance of single-valued attributes, composite or multi-valued attributes, and how they contribute to the normal form\'s principles.',9,104,3,1,20,'The student demonstrates a good grasp of the concept of 1NF, correctly identifying its purpose and benefits. However,  the answer lacks depth in explaining the core principles of single-valued attributes, composite attributes, and multi-valued attributes. To achieve a higher score, the student needs to elaborate on how these concepts contribute to achieving 1NF and provide concrete examples to illustrate their understanding.',7,1),(217,'First normal form','The student has demonstrated a good understanding of First Normal Form (1NF) by correctly stating its definition and purpose, which include ensuring atomicity, reducing redundancy, improving data integrity, and preventing anomalies in relational database design. However, the answer could have been more detailed by explaining the importance of single-valued attributes, composite or multi-valued attributes, and how they contribute to the normal form\'s principles.',9,104,3,1,20,'The student demonstrates a good grasp of the concept of 1NF, correctly identifying its purpose and benefits. However,  the answer lacks depth in explaining the core principles of single-valued attributes, composite attributes, and multi-valued attributes. To achieve a higher score, the student needs to elaborate on how these concepts contribute to achieving 1NF and provide concrete examples to illustrate their understanding.',7,1),(218,'A data type is an attribute of data that defines the kind of value it holds and determines the operations that can be performed on it. It helps the computer system interpret the data correctly, ensuring that variables store and process information in the intended format.','Excellent explanation and examples provided for all terms. Accurate understanding of each term.',2,98,3,1,19,'The student provides a good definition of a data type, accurately capturing the core concept.  While it\'s a complete answer, it lacks specific examples which would elevate it to a 9 or 10. Encouraging the student to provide a simple example (like int, char, float) could further solidify their understanding.',2,0),(219,'#include <stdio.h>\n\nint main() {\n    float num1, num2, num3, average;\n\n    // Prompt the user for input\n    printf(\"Enter three numbers: \");\n    scanf(\"%f %f %f\", &num1, &num2, &num3);\n\n    // Calculate the average\n    average = (num1 + num2 + num3) / 3;\n\n    // Display the result\n    printf(\"The average of the three numbers is: %.2f\\n\", average);\n\n    return 0;\n}\n','Excellent solution with excellent documentation. Good use of loops to take in multiple inputs from the user and calculate their average. Great job!',9,100,3,1,19,'While the code functions correctly and calculates the average of three numbers, it falls short of the \"in-depth analysis with advanced concepts\" expected for a 10-mark question.  \n\nHere\'s why:\n\n* **Limited Scope:** The program only handles three inputs. A more in-depth solution would demonstrate the ability to handle an arbitrary number of inputs using loops or dynamic memory allocation.\n* **Lack of Error Handling:** There\'s no check for invalid user input (e.g., non-numeric values).  A stronger answer would include error handling mechanisms to ensure robustness.\n* **Missed Opportunities:** The question allows for \"advanced concepts.\"  The student could have explored more sophisticated data structures like arrays or linked lists to store and process the numbers, or implemented functions for improved code organization and reusability. \n\n\nHuman review is recommended to assess the student\'s understanding of these advanced concepts and potential for improvement.',6,1),(220,'# Program to calculate the average of three numbers\n\n# Taking input from the user\nnum1 = float(input(\"Enter the first number: \"))\nnum2 = float(input(\"Enter the second number: \"))\nnum3 = float(input(\"Enter the third number: \"))\n\n# Calculating the average\naverage = (num1 + num2 + num3) / 3\n\n# Displaying the result\nprint(f\"The average of the three numbers is: {average}\")\n','Your solution is fairly correct and efficient, but you need to remove the `\"` in your python comment starting characters as it causes a syntax error. Plus, your comments are well written which helps understanding of the program. Code is clean with appropriate use of variables and indentation also makes the code easy to read.',8,99,3,1,19,'The student\'s Python solution demonstrates a good understanding of the core concept. It correctly calculates and displays the average of three numbers.  \n\nHowever, the feedback from the previous AI is accurate; the double quotes in the comment should be single quotes. Additionally, while the code is functional, it lacks some depth expected at this level. \n\nHere\'s how the student could improve:\n\n* **Error Handling:** Implement checks to ensure the user inputs valid numbers (e.g., handle non-numeric input).\n* **Modularization:** Break down the program into functions for input, calculation, and output, promoting reusability and readability.\n* **User Experience:** Enhance the prompt messages for clarity and guide the user through the process more effectively.',7,0),(221,'A Database Management System (DBMS) is software that helps to store, organize, and manage data in a structured way. Instead of keeping information in files, the DBMS allows data to be stored in tables with rows and columns. It also provides features to insert, update, delete, and retrieve data easily using queries. Examples are MySQL, Oracle, and PostgreSQL.','The student provided an accurate and clear explanation of a Database Management System (DBMS). They mentioned the main functions of DBMS, such as storing data in a structured manner, providing ease in inserting, updating, deleting, and retrieving data using queries. The example given is also relevant and useful to illustrate their point. However, it would have been more complete if they had included the role of DBMS in ensuring data integrity, security, and efficient data retrieval as mentioned in the model answer.',2,118,4,1,25,'The student demonstrates a good understanding of DBMS. They accurately describe its core functions like storing data in a structured manner, enabling easy data manipulation through queries, and providing relevant examples. While the answer lacks mentioning data integrity, security, and efficient retrieval, these are advanced concepts that might not be expected at the \"basic explanation\" level for a 2-mark question.  Encouraging the student to explore these aspects further would be beneficial.',2,0),(222,'A DBMS is a system that acts as an interface between the user and the database. It makes sure that the data is stored safely, can be retrieved quickly, and is protected from unauthorized access. It also handles things like concurrency (many people using the database at the same time), backup, and recovery. For instance, when you log into an app, the DBMS is what manages the user data in the background.','The student has provided a clear and concise explanation of what a Database Management System (DBMS) is, mentioning its role in managing user access, ensuring data safety, handling concurrency, backup, and recovery. Although the response could be more detailed by expanding on how DBMS ensures data integrity, it accurately describes the main purpose and functions of a DBMS.',2,118,3,1,25,'The student provides a very good basic explanation of a DBMS, hitting all the key points like user interface, data safety, concurrency, backup/recovery.  While it lacks detail on *how* a DBMS ensures data integrity (which could be expanded upon for a higher score), the core concepts are clearly understood and communicated well.',2,0);
/*!40000 ALTER TABLE `studentanswer` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `studentexam`
--

DROP TABLE IF EXISTS `studentexam`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `studentexam` (
  `StudentExamId` int NOT NULL AUTO_INCREMENT,
  `UserId` int NOT NULL,
  `ExamId` int NOT NULL,
  `Status` varchar(45) DEFAULT NULL,
  `SubmittedAt` datetime DEFAULT NULL,
  PRIMARY KEY (`StudentExamId`),
  UNIQUE KEY `unique_user_exam` (`UserId`,`ExamId`),
  KEY `ExamId` (`ExamId`),
  CONSTRAINT `studentexam_ibfk_1` FOREIGN KEY (`UserId`) REFERENCES `user` (`UserId`),
  CONSTRAINT `studentexam_ibfk_2` FOREIGN KEY (`ExamId`) REFERENCES `exam` (`ExamId`)
) ENGINE=InnoDB AUTO_INCREMENT=34 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `studentexam`
--

LOCK TABLES `studentexam` WRITE;
/*!40000 ALTER TABLE `studentexam` DISABLE KEYS */;
INSERT INTO `studentexam` VALUES (6,4,5,'upcoming','2025-08-01 01:27:02'),(13,3,5,'upcoming','2025-08-03 17:43:59'),(14,3,14,'active',NULL),(15,4,14,'completed','2025-08-06 22:44:07'),(16,3,15,'active',NULL),(17,4,15,'completed','2025-08-07 00:51:02'),(18,3,16,'active',NULL),(19,4,16,'completed','2025-08-07 13:54:24'),(20,3,17,'active',NULL),(21,4,17,'completed','2025-08-14 15:01:29'),(22,3,18,'active',NULL),(23,4,18,'completed','2025-08-14 22:57:40'),(24,3,19,'reviewing','2025-08-16 10:01:41'),(25,4,19,'active','2025-08-15 10:01:26'),(26,3,20,'pending','2025-08-15 22:31:49'),(27,4,20,'reviewing','2025-08-15 13:30:48'),(32,3,25,'reviewing','2025-08-17 10:12:00'),(33,4,25,'reviewing','2025-08-17 10:12:14');
/*!40000 ALTER TABLE `studentexam` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `user`
--

DROP TABLE IF EXISTS `user`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `user` (
  `UserId` int NOT NULL AUTO_INCREMENT,
  `Username` varchar(255) DEFAULT NULL,
  `UserRoleId` int DEFAULT NULL,
  `Password` varchar(255) NOT NULL,
  PRIMARY KEY (`UserId`),
  KEY `fk_user_userrole_idx` (`UserRoleId`),
  CONSTRAINT `fk_user_userrole` FOREIGN KEY (`UserRoleId`) REFERENCES `userrole` (`userRoleID`) ON DELETE SET NULL ON UPDATE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `user`
--

LOCK TABLES `user` WRITE;
/*!40000 ALTER TABLE `user` DISABLE KEYS */;
INSERT INTO `user` VALUES (1,'Atul',1,'Atul'),(2,'Nilesh',2,'Nilesh'),(3,'Hishaam',3,'Hishaam'),(4,'Adesh',3,'Adesh'),(5,'Baboo',2,'Baboo');
/*!40000 ALTER TABLE `user` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `userrole`
--

DROP TABLE IF EXISTS `userrole`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `userrole` (
  `userRoleID` int NOT NULL AUTO_INCREMENT,
  `userRole` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`userRoleID`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `userrole`
--

LOCK TABLES `userrole` WRITE;
/*!40000 ALTER TABLE `userrole` DISABLE KEYS */;
INSERT INTO `userrole` VALUES (1,'Admin'),(2,'Teacher'),(3,'Student');
/*!40000 ALTER TABLE `userrole` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-08-19 20:36:46
