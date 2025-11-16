# Django Login System (Project: Login\_System | App: Loginify)

This is a foundational Django project built as an assignment to demonstrate a complete, simple login and user management system. It includes functionalities for user signup, login, and full CRUD (Create, Read, Update, Delete) operations for user profiles.

-----

## Features

  * **User Authentication:**
      * User **Signup** (Registration)
      * User **Login**
  * **Full CRUD Functionality:**
      * **Create:** New users are created via the Signup page.
      * **Read (All):** A page to view all users in the database.
      * **Read (Single):** A page to find and view a single user's details by email.
      * **Update:** A dedicated page to update a user's email and password.
      * **Delete:** A confirmation page to delete a user from the database.
  * **Django Admin:** The `UserDetails` model is registered with the Django admin panel.
  * **Template-Based Views:** Every operation has a corresponding HTML template for a simple user interface.

-----

## Application Screenshots

Here is a walkthrough of the application's functionality.

### 1\. Authentication Flow

The application handles both successful and unsuccessful login attempts.

| Invalid Login | Successful Login |
| :---: | :---: |
|<img width="437" height="405" alt="Screenshot 2025-11-16 015610" src="https://github.com/user-attachments/assets/5c1de394-038f-4219-9e76-cf1c755cc2dd" /> | <img width="344" height="442" alt="Screenshot 2025-11-16 015639" src="https://github.com/user-attachments/assets/f6c82d03-6e78-46ef-8a8a-5639963c4c5c" /> |

### 2\. User Management (CRUD)

From the success page, you can manage all user profiles.

| User List (Read) | Update User Page (Update) |
| :---: | :---: |
| <img width="406" height="354" alt="Screenshot 2025-11-16 015652" src="https://github.com/user-attachments/assets/6b05695f-bfa1-4159-901c-36bf15dfa99f" /> | <img width="552" height="289" alt="Screenshot 2025-11-16 015706" src="https://github.com/user-attachments/assets/ee399b8b-571d-42df-baa6-706749a5b9b8" /> |

-----

## Project Setup & Installation

Follow these steps to run the project locally.

### 1\. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/DjangoProject.git
cd Login_System
```

### 2\. Create and Activate Virtual Environment

This project was built using the virtual environment `DjangoAssignment` as specified in the assignment.

```bash
# Create the virtual environment
python -m venv DjangoAssignment

# Activate it (Mac/Linux)
source DjangoAssignment/bin/activate

# Activate it (Windows)
.\DjangoAssignment\Scripts\activate
```

### 3\. Install Dependencies

This project only requires Django.

```bash
pip install Django
```

### 4\. Apply Migrations

This will create the database and the `UserDetails` table.

```bash
python manage.py makemigrations Loginify
python manage.py migrate
```

### 5\. Create a Superuser (Task 4)

This allows you to access the Django admin panel.

```bash
python manage.py createsuperuser
```

(Follow the prompts to create your admin user)

### 6\. Run the Server

```bash
python manage.py runserver
```

The application will be running at **`http://127.0.0.1:8000/`**.

You can access the admin panel at `http://127.0.0.1:8000/admin/`.

-----

## Project Structure

```
Login_System/
├── Login_System/       # Main project configuration
│   ├── settings.py     # Project settings
│   └── urls.py         # Project-level URLs
├── Loginify/           # The core application
│   ├── models.py       # Contains the UserDetails model
│   ├── views.py        # All view functions (signup, login, CRUD)
│   ├── urls.py         # App-specific URLs
│   ├── admin.py        # Registers the model with the admin
│   ├── migrations/     # Database changes
│   └── templates/      # All HTML files
│       ├── login.html
│       ├── signup.html
│       ├── success.html
│       ├── user_list.html
│       ├── user_detail.html
│       ├── user_update.html
│       └── user_delete_confirm.html
└── manage.py           # Django's command-line utility
```

-----

## Development Setup

These screenshots show the initial project setup in the terminal and VS Code.

| Terminal Setup | VS Code |
| :---: | :---: |
| <img width="1918" height="898" alt="Screenshot 2025-11-15 185221" src="https://github.com/user-attachments/assets/443901fc-714f-475d-945d-0c517d4cba8b" /> |  <img width="1919" height="990" alt="Screenshot 2025-11-15 191157" src="https://github.com/user-attachments/assets/bb197cd9-f81f-44ac-90a9-8912386b5681" /> |

-----

## Assignment Tasks Completed

  * [x] **Task 1: Setting Up Project** (Project `Login_System`, App `Loginify`, venv `DjangoAssignment`)
  * [x] **Task 2: Create Views and URLs** (A `hello_world` view was created for testing)
  * [x] **Task 3: Define Models, Signup/Login Views, and Templates**
  * [x] **Task 4: Models & Admin** (Superuser created and `UserDetails` model registered)
  * [x] **Task 5: CRUD Operations** (All CRUD operations implemented with dedicated views and templates)
