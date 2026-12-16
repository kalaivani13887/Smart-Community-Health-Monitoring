# Smart Community Health Monitoring and Early Warning System

## 1. Project Overview

The Smart Community Health Monitoring and Early Warning System is a web-based healthcare application developed to monitor individual health conditions and identify potential health risks at an early stage.

The system collects health information such as body temperature, heart rate, blood pressure, age, and symptoms. It allows users to register, log in, submit health details, view health records, and receive basic early warning alerts.

The application uses Python, Streamlit, and SQLite to provide a simple and user-friendly health monitoring platform.

## 2. Objective

To develop a web-based health monitoring system that collects and manages health information, monitors health conditions, and provides early warning alerts for potential health risks.

### Key Objectives

- Monitor individual health conditions.
- Collect and manage health information.
- Identify potential health risks using basic threshold-based checks.
- Provide early warning alerts.
- Maintain health records.
- Display health information through a dashboard.
- Improve community health awareness.
- Support early identification of possible health concerns.

## 3. Problem Statement

Traditional healthcare monitoring often relies on manual record maintenance and regular medical checkups. This can make it difficult to track health conditions and identify potential health risks at an early stage.

### Existing Issues

- Manual health record management.
- Delayed identification of potential health risks.
- Lack of centralized health information.
- Limited community health monitoring.
- Difficulty tracking previous health records.

This project aims to address these challenges through a centralized digital health monitoring platform.

## 4. User Identification

The proposed system is intended to support the following users:

**1. Users**
- Register an account.
- Log in securely.
- View their profile.
- Submit health details.
- View health history.
- Check basic health warning alerts.

**2. Administrators – Future Development**
- Manage registered users.
- Monitor system activities.
- Review community health information.

**3. Healthcare Workers – Future Development**
- Review health information.
- Observe potential warning alerts.
- Support community health monitoring.

## 5. Modules List

### Implemented Modules

1. **User Registration Module** – Allows new users to create an account.
2. **User Login Module** – Authenticates users using email and password.
3. **User Profile Module** – Displays the logged-in user's profile details.
4. **Health Data Collection Module** – Collects age, temperature, heart rate, blood pressure, and symptoms.
5. **Health Monitoring Module** – Displays and processes submitted health information.
6. **Early Warning Alert Module** – Identifies selected health values that cross predefined limits.
7. **Health History Module** – Displays previously submitted health records.
8. **Community Dashboard Module** – Displays total users, health records, warning records, and other records.
9. **Logout Module** – Allows users to end their login session.
10. **Database Management Module** – Stores and retrieves user and health record information using SQLite.

### Planned Modules

- Administrator Management.
- Healthcare Worker Access.
- User-wise Health Record Management.
- Health Alert History.
- Notifications.

## 6. System Use Case Overview

### Actors

- User
- Administrator (planned)
- Healthcare Worker (planned)
- System

### User Use Cases

- User Registration.
- User Login.
- View User Profile.
- Enter Health Details.
- Submit Health Records.
- Monitor Health Conditions.
- Identify Potential Health Risks.
- Generate Early Warning Alerts.
- View Health History.
- View Dashboard.
- Logout.

## 7. Database Requirement Analysis

The system uses SQLite as its database to store and manage user information and health monitoring records.

### Current Database Tables

| Table Name | Description |
|---|---|
| Users | Stores user registration and login details. |
| Health_Records | Stores health monitoring information such as temperature, heart rate, blood pressure, and symptoms. |

### Current Database Features

- User registration and authentication.
- Password hashing.
- Health data storage.
- Health information retrieval.
- Health record display.
- Dashboard data retrieval.

### Planned Database Enhancements

- Health_Alerts table.
- Admin table.
- Notifications table.
- Audit_Logs table.
- User-wise health record relationships.

## 8. Database Schema Design

### Current Tables

**Users Table**
- id
- name
- age
- gender
- email
- password

**Health_Records Table**
- id
- name
- age
- temperature
- heart_rate
- blood_pressure
- symptoms

### Planned Entity Relationships

- One User → Many Health Records.
- One Health Record → Potential Health Alerts.
- One Administrator → Many System Activities.

The user-wise relationship between users and health records is planned for a future database enhancement.

## 9. UI Wireframe Design

### Login Screen
- Email
- Password
- Login Button
- Registration Option

### Registration Screen
- Name
- Age
- Gender
- Email
- Password
- Confirm Password
- Register Button

### User Profile Screen
- User ID
- Name
- Age
- Gender
- Email

### Health Monitoring Screen
- User Name
- Age
- Body Temperature
- Heart Rate
- Blood Pressure
- Symptoms
- Submit Button

### Dashboard Screen
- Total Registered Users
- Total Health Records
- Warning Records
- Other Records

### Early Warning Alerts Screen
- Latest Health Report
- Temperature Warning
- Heart Rate Warning
- Blood Pressure Warning
- Symptoms Information

## 10. Navigation and Form Design

### Navigation Menu

- Home
- Register
- Login
- Profile
- Health Monitoring
- Health History
- Alerts
- Dashboard
- Logout

### User Registration Form

- Name
- Age
- Gender
- Email
- Password
- Confirm Password

### Health Monitoring Form

- Name
- Age
- Temperature
- Heart Rate
- Blood Pressure
- Symptoms

## 11. Design Review

### Usability
- Simple and user-friendly interface.
- Easy health data entry.
- Clear navigation.
- Understandable warning messages.

### Performance
- Health data submission through Streamlit forms.
- SQLite database operations.
- Health record retrieval.
- Dashboard information display.

### Security
- Password hashing using SHA-256.
- User authentication.
- Login session management.
- Basic access checks for the profile page.

### Scalability
- Support for multiple registered users.
- Expandable health records.
- Additional health monitoring features.
- Future AI integration.

## 12. Frontend Environment Setup

### Technology Stack

| Component | Technology |
|---|---|
| Frontend Framework | Streamlit |
| Programming Language | Python |
| Database | SQLite |
| Database Connectivity | SQLite3 |
| Password Hashing | hashlib |
| Development Environment | Visual Studio Code |
| Operating System | Windows |

### Frontend Features

- User registration interface.
- User login interface.
- User profile interface.
- Health monitoring form.
- Community dashboard.
- Early warning alert interface.
- Health history display.
- Logout functionality.

## 13. Current Implementation Status

The following features have been developed and integrated:

- Streamlit application setup.
- User registration and login.
- SQLite database connectivity.
- Password hashing.
- Health data collection.
- Basic health risk identification.
- Early warning alerts.
- Dashboard with health record statistics.
- Health history display.
- User profile display.
- Logout functionality.

The early warning system currently uses predefined threshold-based conditions. These alerts are basic project indicators and are not medical diagnoses.

## 14. Future Enhancements

- AI-based health risk prediction.
- Real-time health monitoring.
- SMS and email notifications.
- Mobile application integration.
- Interactive health analytics.
- Wearable device integration.
- Community disease trend analysis.
- Cloud-based health data management.
- Administrator dashboard.
- Healthcare worker access.
- User-wise health history.

## 15. Final Outcome

The Smart Community Health Monitoring and Early Warning System provides a centralized platform for collecting, storing, and monitoring health information.

The system allows users to register, log in, submit health details, view their profiles, access previous health records, and receive basic early warning alerts.

It aims to improve health awareness and support the early identification of potential health concerns.

## 16. Project Status

**Currently in Development**

The initial Streamlit application, user registration and login, user profile, health monitoring form, SQLite database integration, dashboard, health history, early warning alerts, and logout functionality have been developed.

Further enhancements such as administrator management, healthcare worker access, AI-based prediction, real-time monitoring, and notification services are planned for future development.
