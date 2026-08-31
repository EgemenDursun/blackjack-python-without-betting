# Terminal Blackjack (Pure Gameplay Edition)

A simple, command-line Blackjack game written in Python. This was built as my first major Python project to practice core programming concepts like game state evaluation, while loops, and list manipulation.

## About the Game
This version focuses entirely on the core mechanics of Blackjack. It is designed for exactly **3 participants** (2 Players vs. 1 House/Dealer). 

- **No Betting System:** There are no chips, wagers, or bankrolls. The game is purely about drawing cards, beating the dealer, and tracking wins/losses per round.
- **Scalable Logic:** The game currently supports 2 players, but the code is structured in a way that makes it very easy to scale. You can add Player 3, Player 4, or more simply by replicating the existing player turn and evaluation logic.
- **Authentic Rules:** Includes dynamic Ace value handling (1 or 11), automatic Natural Blackjack detection, and a visible dealer upcard so players can make strategic decisions.

## How to Play
Run the script in your terminal:
`python blackjack_final(no_betting).py`

Follow the on-screen prompts to type `hit` or `stay` during your turn.
