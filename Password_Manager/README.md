# 🔐 Password Manager

A simple desktop Password Manager built using **Python and Tkinter**. It allows users to generate strong passwords, save website credentials in a JSON file, and search for previously saved account details.

## ✨ Features

- **Password Generator:** Generates random passwords containing letters, numbers, and symbols.
- **Clipboard Integration:** Automatically copies generated passwords to the clipboard.
- **Save Credentials:** Stores website names, email addresses/usernames, and passwords in a JSON file.
- **Search Functionality:** Searches for saved credentials using the website name.
- **Input Validation:** Checks that all fields are filled before saving.
- **Confirmation Dialog:** Asks for confirmation before storing credentials.
- **JSON Data Storage:** Uses Python's JSON module to read and update stored information.

## 🛠️ Technologies Used

- Python
- Tkinter – GUI development
- JSON – Data storage
- Pathlib – File path management
- Pyperclip – Clipboard integration

## 📁 Project Structure

```text
Password_Manager/
│
├── main.py
├── logo.png
├── data.json          # Generated locally
├── README.md
└── .gitignore
```

## 🚀 How to Run

1. Clone or download this repository.
2. Install the required external package:

   ```bash
   pip install pyperclip
   ```

3. Run the application:

   ```bash
   python main.py
   ```

4. Enter a website, email/username, and password.
5. Generate a password or enter your own.
6. Click **Add** to save the credentials.
7. Enter a website name and click **Search** to retrieve saved credentials.

## 📚 What I Learned

Through this project, I practised:

- Building desktop applications with Tkinter.
- Working with functions and event-driven programming.
- Reading, writing, and updating JSON files.
- Handling files and paths using `pathlib`.
- Generating random passwords using Python's `random` module.
- Using message boxes for user interaction.
- Integrating external Python packages.

## ⚠️ Security Note

This is a learning project. Credentials are currently stored in plain text in a local JSON file. It is not intended for storing real or sensitive passwords.

The actual `data.json` file is excluded from version control to prevent accidental exposure of personal credentials.