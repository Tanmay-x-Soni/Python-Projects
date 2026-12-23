# 🔐 Password Manager

A simple desktop Password Manager built using Python and Tkinter. This application allows users to generate random passwords, copy them to the clipboard, and save website login details locally.

## ✨ Features

- **Graphical User Interface:** Built using Tkinter.
- **Password Generator:** Generates random passwords containing letters, numbers and symbols.
- **Clipboard Integration:** Automatically copies generated passwords using Pyperclip.
- **Input Validation:** Checks that all fields are filled before saving.
- **Confirmation Dialog:** Asks for confirmation before saving password details.
- **Local Storage:** Saves website names, email/username and passwords in a text file.
- **Append Mode:** Preserves previously saved entries when adding new ones.

## 🛠️ Technologies Used

- Python
- Tkinter
- Random
- Pyperclip
- File Handling

## 📂 Project Structure

```text
Password_Manager/
│
├── main.py
├── logo.png
├── README.md
└── .gitignore
```

The `data.txt` file is generated locally when passwords are saved and is intentionally excluded from version control.

## ⚙️ Requirements

- Python 3.x
- Pyperclip library

Install Pyperclip:

```bash
pip install pyperclip
```

Tkinter is included with most standard Python installations.

## ▶️ How to Run

1. Clone the repository:

```bash
git clone <your-repository-url>
```

2. Navigate to the project directory:

```bash
cd Password_Manager
```

3. Install the required library:

```bash
pip install pyperclip
```

4. Run the application:

```bash
python main.py
```

## 📖 How to Use

1. Enter the website name.
2. Enter your email or username.
3. Enter a password manually or click **Generate Password**.
4. Generated passwords are automatically copied to your clipboard.
5. Click **Add** to save the details.
6. Confirm the details in the popup window.
7. Your information is appended to the local `data.txt` file.

## 📚 Concepts Practiced

- Tkinter GUI development
- Widgets and geometry management using `grid()`
- Python functions
- List comprehension
- Random password generation
- Clipboard integration
- File handling and append mode
- Input validation
- Messagebox dialogs
- Python modules and imports

## ⚠️ Security Note

This project is an educational exercise. Passwords are currently stored in plain text without encryption. It is not intended for storing real account credentials.

---

**Built as part of my Python learning journey through the 100 Days of Code: The Complete Python Pro Bootcamp by Dr. Angela Yu.**