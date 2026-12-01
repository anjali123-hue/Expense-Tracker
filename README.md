# Cloud-Based Expense Tracker | AWS EC2 & Amazon RDS

## About the Project

The Cloud-Based Expense Tracker is a web application developed using Python Flask and MySQL to help users manage and monitor their daily expenses.

The application is hosted on **Amazon EC2**, while **Amazon RDS (MySQL)** is used for cloud-based database management. The project demonstrates practical implementation of cloud computing, database connectivity, AWS networking configurations, and access management.

## Key Features

- **Expense Management:** Add, edit, and manage daily expenses.
- **Category-wise Tracking:** Organize expenses into different categories.
- **Interactive Dashboard:** Visualize spending patterns using charts.
- **Search & Filter:** Filter expenses based on dates and categories.
- **Monthly Budget:** Set a monthly budget of ₹5,000 with warning notifications.
- **CSV Export:** Export expense records for offline analysis.
- **Dark Mode:** Switch between light and dark themes.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| MySQL | Relational database |
| Amazon EC2 | Cloud application hosting |
| Amazon RDS | Managed cloud database |
| AWS Security Groups | Network traffic configuration |
| HTML & CSS | Frontend development |
| JavaScript | Frontend functionality |
| Chart.js | Data visualization |

## AWS Cloud Implementation

### 1. Amazon EC2
- Hosted the Python Flask application on an EC2 instance.
- Configured the application environment for cloud deployment.
- Established connectivity between the application and the cloud database.

### 2. Amazon RDS
- Used Amazon RDS with MySQL as the database service.
- Stored and managed expense records in the cloud database.
- Connected the Flask application to the RDS MySQL instance.

### 3. Networking & Security Configuration
- Configured AWS Security Groups for inbound and outbound traffic.
- Worked with TCP port **3306** for MySQL database connectivity.
- Configured network rules to enable communication between EC2 and RDS.
- Used MySQL database authentication for database access.

**Security note:** The development configuration included an inbound rule using `0.0.0.0/0`. For production deployment, MySQL port 3306 should be restricted to the EC2 security group or other explicitly authorized sources.

## Project Architecture

```text
          USER
            |
            v
       WEB BROWSER
            |
            v
     AMAZON EC2 INSTANCE
            |
      Python Flask
            |
      TCP CONNECTION
        Port 3306
            |
            v
       AMAZON RDS
        MySQL DB
            |
            v
     EXPENSE RECORDS
```
