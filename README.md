# Student Wellbeing Companion

## Project Overview

Student Wellbeing Companion is a full-stack web application designed to provide an integrated digital platform for student wellbeing and academic management.

The system combines emotional self-monitoring, AI-assisted conversational support, academic task management, peer-to-peer communication, and counselling request management within a unified application.

It aims to improve accessibility to student support services and encourage a balanced approach to academic responsibilities and personal wellbeing.

## Key Features

- **User Authentication:** Student registration, login, logout, and session management.
- **Student Dashboard:** Centralised interface for accessing application modules.
- **Mood Tracker:** Emotional self-monitoring and mood recording.
- **Study Planner:** Academic task organisation and management.
- **Reminders:** Task reminder management.
- **AI Assistant:** AI-assisted conversational interface for supportive student interaction.
- **Peer Support:** Multi-user communication that allows authenticated students to publish queries and respond to other students.
- **Counselling Management:** Digital counselling request submission and management.
- **Notification System:** Updates regarding important activities and counselling request status.
- **Admin Dashboard:** Administrative interface for managing student information and counselling requests.
- **Request Management:** Approval and rejection workflow for counselling requests.

## Technology Stack

### Frontend
- React.js
- Vite
- JavaScript
- HTML5
- CSS3

### Backend
- Python
- Flask
- REST API

### Database
- MySQL

## System Architecture

The application follows a three-tier architecture:

1. **Presentation Layer:** React.js provides the user interface and handles client-side interactions.
2. **Application Layer:** Python Flask processes API requests, application logic, and authentication.
3. **Data Layer:** MySQL manages persistent storage and retrieval of application data.

## Application Workflow

1. Students register and authenticate through the application.
2. Authenticated students access the centralised dashboard.
3. Students use academic and wellbeing modules.
4. Students can publish queries and respond to other students through Peer Support.
5. Students can submit counselling requests.
6. Administrators review and manage counselling requests.
7. Students receive notifications about request updates.

## Installation and Setup

### Prerequisites
- Python
- Node.js and npm
- MySQL Server
- Git

### Backend Setup

```bash
cd backend
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install backend dependencies:

```bash
pip install -r requirements.txt
```

Configure the required database credentials and environment variables before starting the backend.

Run the Flask application:

```bash
python app.py
```

### Frontend Setup

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the local frontend URL displayed in the terminal.

## Database Configuration

Create the required MySQL database and configure the database connection details according to the backend configuration.

Do not upload database passwords, secret keys, or private user information.

## Future Enhancements

- Mobile application development.
- Enhanced student progress monitoring.
- Improved accessibility.
- Additional student wellbeing resources.
- Advanced reporting and analytics.

## Project Purpose

The project aims to bring academic organisation and student wellbeing support together through a unified digital platform.
