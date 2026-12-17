# U.S. States Game

A Python-based educational guessing game where players try to identify all 50 states of the United States on a blank map.

The game uses Turtle Graphics to display the map and Pandas to handle state data and coordinates.

## 🎮 How to Play

1. Run the `main.py` file.
2. A blank map of the United States will appear.
3. Enter the name of a US state in the input box.
4. If the answer is correct, the state's name will appear at its corresponding location on the map.
5. Keep guessing until you identify all 50 states.
6. Exit the game to generate a CSV file containing the states you still need to learn.

## ✨ Features

- Interactive map using Python Turtle Graphics.
- Guessing system for all 50 US states.
- Displays correctly guessed states at their map coordinates.
- Tracks the number of correctly guessed states.
- Prevents duplicate guesses from being counted.
- Generates a CSV file containing unguessed states when the game ends.

## 🛠️ Technologies Used

- **Python** – Core programming language.
- **Turtle** – Graphics and map interaction.
- **Pandas** – Reading, filtering and processing state data.
- **CSV** – Storing state information and exporting missing states.

## 📂 Project Structure

```text
us-states-game/
│
├── main.py
├── 50_states.csv
├── blank_states_img.gif
└── states_to_learn.csv
```

`states_to_learn.csv` is generated after exiting the game.

## ⚙️ Requirements

- Python 3.x
- Pandas library

Install Pandas using:

```bash
pip install pandas
```

## ▶️ Run the Project

Clone the repository:

```bash
git clone <your-repository-url>
```

Navigate to the project directory:

```bash
cd us-states-game
```

Run the game:

```bash
python main.py
```

## 📚 Concepts Practiced

- Reading and processing CSV files.
- Working with Pandas DataFrames.
- Filtering data using conditions.
- Converting DataFrame columns into Python lists.
- List comprehension.
- Python loops and conditional statements.
- Turtle graphics and object positioning.
- File handling and exporting data.

---

**A small project built as part of my Python learning journey through the 100 Days of Code: The Complete Python Pro Bootcamp by Dr. Angela Yu.**