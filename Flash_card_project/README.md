# 🇫🇷 French Flash Card App

A desktop flashcard application built using **Python and Tkinter** to help users learn French vocabulary through interactive flashcards.

The application displays a French word and automatically flips the card after a few seconds to reveal its English translation. Users can mark words they already know, and their learning progress is saved locally.

## ✨ Features

- **Interactive Flashcards:** Displays French words with their English translations.
- **Automatic Card Flip:** Automatically reveals the English translation after 3 seconds.
- **Random Word Selection:** Selects words randomly from the vocabulary list.
- **Learning Progress:** Mark words as known to remove them from future practice.
- **Progress Persistence:** Saves remaining words in a CSV file so progress is maintained between sessions.
- **Completion Message:** Notifies the user when all vocabulary words have been learned.
- **Graphical Interface:** Built with Tkinter Canvas and image assets.

## 🛠️ Technologies Used

- **Python** – Core application logic.
- **Tkinter** – GUI development.
- **Pandas** – Reading, processing, and updating CSV data.
- **Pathlib** – Managing file and directory paths.
- **Random** – Random vocabulary selection.

## 📁 Project Structure

```text
Flash_card_project/
│
├── main.py
│
├── data/
│   ├── french_words.csv
│   └── words_to_learn.csv    # Generated locally
│
├── images/
│   ├── card_back.png
│   ├── card_front.png
│   ├── right.png
│   └── wrong.png
│
├── README.md
└── .gitignore
```

## 🚀 Installation & Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/Tanmay-x-Soni/Python-Projects.git
   ```

2. Navigate to the project directory:

   ```bash
   cd Python-Projects/Flash_card_project
   ```

3. Install the required dependency:

