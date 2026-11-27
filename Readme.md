# Smart Help Desk

A web-based support ticket management system built using Python Flask and MySQL. The application allows users to raise support tickets and retrieve their submitted ticket details using a unique ticket ID.

## 1. Project Overview

Smart Help Desk is designed to simplify the process of reporting and tracking support issues. Users can submit their issues through a web interface, and the application stores the ticket information in a MySQL database.

Each ticket is assigned a unique ID, which can be used to retrieve the corresponding ticket details.

## 2. Features

- Raise support tickets through a web form.
- Collect user name, email, issue category, and description.
- Generate a unique ticket ID for every submitted ticket.
- Store ticket information in a MySQL database.
- Retrieve submitted ticket details using the ticket ID.
- Validate and process user-submitted form data.

## 3. Technologies Used

- **Programming Language:** Python
- **Backend Framework:** Flask
- **Database:** MySQL
- **Frontend:** HTML, CSS, JavaScript
- **Development Environment:** Visual Studio Code

## 4. Project Folder Structure

```text
Smart-Help-Desk/
│
├── app.py
├── templates/
│   ├── index.html
│   ├── ticket.html
│   └── ...
│
├── static/
│   ├── style.css
│   └── ...
│
├── requirements.txt
└── README.md
```

*Note: Update the folder and file names above to match your actual project structure.*

## 5. Installation and Setup

**Step 1: Clone the repository**

```bash
git clone <your-repository-url>
```

**Step 2: Navigate to the project directory**

```bash
cd Smart-Help-Desk
```

**Step 3: Install the required dependencies**

```bash
pip install -r requirements.txt
```

**Step 4: Configure the MySQL database**

- Create a MySQL database.
- Create the required tickets table.
- Configure the database connection details in the application.

## 6. How to Run the Application

Run the following command in the VS Code terminal:

```bash
python app.py
```

Open the local URL displayed in the terminal in your web browser to access the application.

## Project Status

Developed as a practical Python full-stack project to gain hands-on experience with Flask, backend development, MySQL database integration, and web application development.