
from Services.services import *

class GameUI:
    def __init__(self, game_service):
        self.game_service = game_service

    def display_welcome_message(self):
        """Display the welcome message."""
        print("Welcome to Connect Four!")

    def display_board(self, board):
        """Display the current board state."""
        for row in board:
            # Create an empty list to hold the string representation of each cell
            row_display = []

            # Iterate through each cell in the current row
            for cell in row:
                # If the cell is None, append '.' to the row display
                if cell is None:
                    row_display.append('.')
                else:
                    # If the cell is not None, convert it to a string and append it
                    row_display.append(str(cell))

            # Join the row's string representations with a space as a separator
            row_string = ' '.join(row_display)

            # Print the joined string
            print(row_string)

        # Print a blank line for separation after displaying the board
        print()

    def get_player_move(self):
        if self.game_service.game_state.current_player == 'X':
            while True:
                try:
                    column = int(input("Enter the column (0-6): "))
                    if column < 0 or column >= 7:
                        print("Invalid input. Column must be between 0 and 6.")
                    else:
                        return column
                except ValueError:
                    print("Invalid input. Please enter an integer between 0 and 6.")
        else:
            # AI's turn
            print("AI is making a move...")
            return self.game_service.ai_move()

    def display_winner(self, winner):
        """Display the winner."""
        print(f"Player {winner} wins!")
