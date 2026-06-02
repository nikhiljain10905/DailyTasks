# 📝 DailyTasks

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask" />
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite" />
  <img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white" alt="HTML5" />
  <img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white" alt="CSS3" />
</p>

**DailyTasks** is a lightweight, user-friendly To-Do List web application built with **Flask** and **SQLite**. It is designed to help users efficiently manage their daily activities by providing seamless task creation, status tracking, and deletion capabilities.

---

## ✨ Features

* **➕ Quick Task Creation:** Easily add new tasks to your list using a simple and intuitive text input.
* **📋 Organized Viewing:** View all your tasks in a clean list format, automatically sorted by their creation ID.
* **🔄 Dynamic Status Tracking:** Seamlessly cycle through task statuses stepwise: `Pending` → `Working` → `Done` (and reverse) to keep track of your progress.
* **🗑️ Task Management:** Delete individual tasks when they are no longer needed.
* **🧹 Bulk Clear:** Clear all tasks from the board at once for a fresh start.
* **🎨 Clean UI:** Features a simple, minimalistic, and distraction-free user interface styled with custom CSS.
* **💾 Data Persistence:** Utilizes an SQLite database to ensure your tasks are securely saved and persist across application restarts.

---

## 🛠️ Tech Stack

### Backend & Database
* **Language:** Python 3
* **Framework:** Flask (Micro Web Framework)
* **Database:** SQLite

### Frontend
* HTML5
* CSS3 (Vanilla)

---

## ⚙️ Installation & Setup

Follow these instructions to get a local copy of DailyTasks up and running on your machine.

### Prerequisites
* [Python 3.x](https://www.python.org/downloads/) installed on your system.
* Git installed on your system.

### Step-by-Step Setup

1. **Clone the Repository:**
   Open your terminal or command prompt and run:
   ```bash
   git clone https://github.com/nikhiljain10905/DailyTasks.git
   cd DailyTasks
   ```

2. **Set Up a Virtual Environment (Recommended):**
   Create and activate a virtual environment to manage project dependencies.
   * **Windows:**
     ```bash
     python -m venv venv
     venv\Scripts\activate
     ```
   * **Mac/Linux:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install Dependencies:**
   Install Flask (and any other dependencies) using pip:
   ```bash
   pip install Flask
   ```


4. **Run the Application:**
   Start the Flask development server:
   ```bash
   python app.py
   # OR
   # flask run
   ```

5. **Access the App:**
   Open your web browser and navigate to:
   ```
   http://127.0.0.1:5000/
   ```

---

## 👨‍💻 Author

**Nikhil Jain**
* GitHub: [@nikhiljain10905](https://github.com/nikhiljain10905)

---

<p align="center">
  <i>If you found this project helpful, please consider giving it a ⭐️ on GitHub!</i>
</p>
