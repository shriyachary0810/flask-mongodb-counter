# 🚀 Flask MongoDB Counter

### Python Flask | MongoDB | Docker | Docker Compose

A containerized web application built using **Python Flask and MongoDB**, designed to demonstrate backend development, database integration, Docker containerization, and multi-container application management.

The application maintains a visit counter by storing and updating the number of visits in MongoDB. Docker is used to package the application and its dependencies, while Docker Compose simplifies the management of the Flask and MongoDB services.

---

## 📌 Project Overview

The Flask MongoDB Counter is a simple web application that tracks the number of times users visit the application.

Whenever a user accesses the application:

- Flask handles the incoming HTTP request.
- The application connects to MongoDB.
- MongoDB stores and updates the visit count.
- Flask retrieves the updated count.
- The application displays the total number of visits on the webpage.

The application runs using separate Docker containers for Flask and MongoDB.

---

## 🎯 Project Objectives

- Develop a backend application using Python Flask.
- Integrate MongoDB as a database.
- Understand communication between multiple application services.
- Containerize applications using Docker.
- Configure and manage services using Docker Compose.
- Learn Docker images, containers, networking, and volumes.
- Practice application deployment and troubleshooting.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| MongoDB | NoSQL database |
| Docker | Application containerization |
| Docker Compose | Multi-container management |
| HTML | Webpage structure |
| Git | Version control |
| GitHub | Source code management |

---

## 🏗️ Project Architecture

The application follows a simple multi-container architecture.

```text
             User / Web Browser
                     |
                     |
                 HTTP Request
                     |
                     v
             Flask Application
                (Python)
                     |
                     |
              MongoDB Connection
                     |
                     v
                MongoDB
                Database
                     |
                     |
              Update Visit Count
                     |
                     v
              Return Response
                     |
                     v
              Display Visit Count
```

### Docker Architecture

```text
              Docker Environment
                      |
             Docker Compose
                      |
             ------------------
             |                |
             v                v
       Flask Container   MongoDB Container
          (Web App)        (Database)
             |                |
             |----------------|
                Communication
                through Docker
                   Network
```

---

## 📂 Project Structure

```text
flask-mongodb-counter/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── README.md
│
└── templates/
    └── index.html
```

### File Descriptions

- **app.py:** Contains the Flask application and MongoDB connection logic.
- **requirements.txt:** Lists the Python dependencies required by the application.
- **Dockerfile:** Defines the instructions to build the Flask application Docker image.
- **docker-compose.yml:** Configures and runs the Flask and MongoDB containers together.
- **templates/index.html:** Contains the HTML page used to display the visit counter.
- **README.md:** Provides project documentation and setup instructions.

---

## ⚙️ Prerequisites

Before running the application, ensure that the following tools are installed:

- Python
- Docker Desktop
- Docker Compose
- Git
- Visual Studio Code

---

## 🚀 Installation & Setup

### Step 1: Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### Step 2: Navigate to the Project Directory

```bash
cd flask-mongodb-counter
```

### Step 3: Build and Start Docker Containers

```bash
docker compose up --build
```

This command builds the Flask application image and starts the Flask and MongoDB services.

### Step 4: Access the Application

Open your browser and visit:

```text
http://localhost:5000
```

The application displays the current visit count.

### Step 5: Stop the Containers

```bash
docker compose down
```

---

## 🐳 Docker Commands

Some useful Docker commands used in this project:

| Command | Description |
|---|---|
| `docker --version` | Check Docker version |
| `docker ps` | List running containers |
| `docker ps -a` | List all containers |
| `docker images` | List available images |
| `docker compose up --build` | Build and start services |
| `docker compose down` | Stop and remove containers |
| `docker compose logs` | View application logs |
| `docker compose restart` | Restart services |
| `docker compose down -v` | Stop containers and remove Compose-managed volumes |

---

## 🔄 Application Workflow

1. A user opens the Flask application in a web browser.
2. Flask receives the request.
3. Flask establishes a connection with MongoDB.
4. MongoDB retrieves the existing visit count.
5. The application increments the count.
6. The updated count is stored in MongoDB.
7. Flask returns the updated count to the browser.

---

## 📚 Key Concepts Learned

Through this project, I explored the following concepts:

- Python Flask application development.
- MongoDB database connectivity.
- NoSQL database operations.
- Docker image creation.
- Docker container lifecycle management.
- Docker Compose configuration.
- Multi-container application architecture.
- Container networking.
- Persistent database storage using Docker volumes.
- Application debugging and troubleshooting.
- Git and GitHub repository management.

---

## 🎯 Learning Outcomes

This project helped me gain practical knowledge of backend application development and containerization.

It strengthened my understanding of how Python applications communicate with databases and how Docker can simplify application deployment by packaging services into isolated containers.

---

## 👩‍💻 Author

**Shriya Chary**

Python Developer | AI Engineer | Generative AI Enthusiast

- GitHub: [@shriyachary0810](https://github.com/shriyachary0810)
- LinkedIn: [Connect with me](https://www.linkedin.com/in/shriya08/)

---

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ star!

**Happy Coding! 🚀**
