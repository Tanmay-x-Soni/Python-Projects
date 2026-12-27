# 🎂 Birthday Wisher – Python Automation

A Python application that automatically sends personalized birthday wishes through email using Gmail SMTP. It reads birthday records from a CSV file, checks whether someone's birthday matches the current date, selects a random letter template, and sends an email.

The project is further automated using **GitHub Actions**, allowing it to execute daily without requiring a computer to remain switched on.

## ✨ Features

- **Birthday Detection:** Checks birthdays against the current date using Python's `datetime` module.
- **CSV Data Processing:** Reads birthday records using Pandas.
- **Dictionary Comprehension:** Organizes birthday records using month and day as dictionary keys.
- **Random Letter Selection:** Selects one of three predefined birthday letter templates.
- **Personalized Emails:** Replaces `[NAME]` in the selected letter with the recipient's name.
- **Email Automation:** Sends birthday emails using Gmail SMTP.
- **Scheduled Execution:** Automatically runs every day through GitHub Actions.
- **Secure Credentials:** Uses environment variables and GitHub Secrets to protect email credentials.

## 🛠️ Technologies Used

- Python
- Pandas
- datetime
- pathlib
- smtplib
- os
- GitHub Actions
- YAML

## 📁 Project Structure

```text
Birthday Wisher/
│
├── main.py
├── birthdays.csv
│
├── letter_templates/
│   ├── letter_1.txt
│   ├── letter_2.txt
│   └── letter_3.txt
│
└── README.md

.github/
└── workflows/
    └── birthday_wisher.yml
```

## ⚙️ How It Works

1. Reads birthday information from `birthdays.csv` using Pandas.
2. Retrieves the current day and month using Python's `datetime` module.
3. Creates a dictionary with birthday month and day as keys.
4. Checks whether today's date exists in the dictionary.
5. If a birthday matches, selects a random letter template.
6. Replaces the `[NAME]` placeholder with the birthday person's name.
7. Connects to Gmail's SMTP server and sends the personalized email.

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/Tanmay-x-Soni/Python-Projects.git
```

### 2. Navigate to the project directory

```bash
cd "Python-Projects/Sending Emails/Birthday Wisher"
```

### 3. Install dependencies

```bash
pip install pandas
```

### 4. Configure environment variables

Set the following environment variables:

- `EMAIL` – Your Gmail address.
- `EMAIL_PASSWORD` – Your Gmail App Password.

### 5. Run the application

```bash
python main.py
```

## ⏰ GitHub Actions Automation

The project uses GitHub Actions to execute the Python script automatically every day.

The workflow:

- Checks out the repository.
- Sets up the Python environment.
- Installs Pandas.
- Loads Gmail credentials through GitHub Secrets.
- Executes `main.py` on a daily schedule.

**Schedule:** 9:00 AM IST every day.

The workflow also supports manual execution through the GitHub Actions tab.

### Required GitHub Secrets

Configure these under:

**Repository Settings → Secrets and variables → Actions**

| Secret | Description |
|---|---|
| `EMAIL` | Gmail address |
| `EMAIL_PASSWORD` | Gmail App Password |

## 📚 Concepts Learned

- Working with CSV files using Pandas.
- Accessing DataFrame rows using `iterrows()`.
- Dictionary comprehension.
- Tuples as dictionary keys.
- Date and time handling using `datetime`.
- File and directory handling using `pathlib`.
- Random selection using `random`.
- Sending emails using SMTP.
- Working with environment variables.
- Securing credentials using GitHub Secrets.
- Automating Python scripts using GitHub Actions and cron scheduling.

## 🔐 Security Note

Email credentials are accessed through environment variables rather than being hardcoded into the source code. GitHub Secrets are used to securely provide credentials during automated execution.

Avoid committing personal birthday information or actual email credentials to a public repository.

## 👨‍💻 Author

**Tanmay Soni**

GitHub: [Tanmay-x-Soni](https://github.com/Tanmay-x-Soni)