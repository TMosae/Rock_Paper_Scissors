# Rock, Paper, Scissors (Best-of-Three CLI Game)

A classic command-line Rock, Paper, Scissors game built in Python. Play against the computer in a best-of-three match featuring score tracking, randomized computer moves, and input validation.

## Features

• Best-of-Three Match Format: Automatically plays until either the player or the computer reaches 2 wins (ties do not count toward the score).
• Randomized AI Opponent: Uses Python's random module to select moves unpredictably from a list of valid choices.
• Graceful Input Handling: Sanitizes user input (.lower().strip()) and rejects invalid entries without crashing the game.
• Live Score Tracking: Displays the updated score after every round and announces the final match winner.

## Concepts Practiced

• Python lists and random selection (random.choice)
• Conditional branching (if / elif / else)
• while loops and loop control (continue)
• String formatting and input sanitization

## Getting Started


### Prerequisites

• Python 3.x installed on your machine

### How to Run

1. Clone the repository:bash
git clone https://github.com/TMosae/Rock_Paper_Scissors.git
Use code with caution.
2. Navigate into the project directory:bash
cd Rock_Paper_Scissors
Use code with caution.
3. Run the script:bash
python3 rps.py
Use code with caution.

### Example Gameplay

### text
Welcome to Rock, Paper, Scissors! First to 2 wins (Best of 3).

Enter rock, paper, or scissors: rock
Computer chose: scissors
You win this round!
Score -> You: 1 | Computer: 0

Enter rock, paper, or scissors: paper
Computer chose: paper
It's a tie! No points awarded.
Score -> You: 1 | Computer: 0

Enter rock, paper, or scissors: scissors
Computer chose: paper
You win this round!
Score -> You: 2 | Computer: 0

--- GAME OVER ---
Congratulations! You won the best-of-three match!
Use code with caution.


