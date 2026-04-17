from Domain.domain import *
from Services.entities import *
from Repository.repositories import *
import random

class GameService:
    def __init__(self):
        self.repository = GameRepository()
        self.game_state = self.repository.get_game_state()

    def is_game_over(self):
        """
           Purpose:
               Checks if the game is over either by a winner being declared or the board being full.

           Arguments:
               self: Refers to the instance of the GameService class.

           Returns:
               bool: True if the game is over, False otherwise.
           """

        return self.game_state.winner is not None or self.board_full()

    def board_full(self):
        """
            Purpose:
                Determines if the board is completely filled, meaning no more moves can be played.

            Arguments:
                self: Refers to the instance of the GameService class.

            Returns:
                bool: True if the board is full, False otherwise.
            """
        for row in self.game_state.board:
            if None in row:
                return False
        return True

    def get_board(self):
        """
            Purpose:
                Retrieves the current state of the game board.

            Arguments:
                self: instance of the GameService class.

            Returns:
                list: A 2D list representing the game board's current state.
            """
        return self.game_state.board

    def get_winner(self):
        """
           Purpose:
               Retrieves the winner of the game.

           Arguments:
               self: Refers to the instance of the GameService class.

           Returns:
               str or None: The winner ('X' or 'O') if a winner is declared, otherwise None.
           """
        return self.game_state.winner

    def play_move(self, column):            #column parameter is the players choice
        """
        Purpose:
            Handles a player's move, places a piece, checks for a winner,
            switches players, and saves the game state.

        Arguments:
            self: Refers to the instance of the GameService class.
            column: (int) The column chosen by the player to drop their piece.

        Returns:
            None

        Effects:
            - Places the current player's piece in the chosen column.
            - Checks for and sets the winner if applicable.
            - Switches to the next player if no winner.
            - Saves the updated game state in the repository.
        """

        for row in reversed(self.game_state.board):     #reverse used to mimic gravity
            if row[column] is None:
                row[column] = self.game_state.current_player
                if self.check_winner():
                    self.game_state.set_winner(self.game_state.current_player)
                else:
                    self.game_state.switch_player()
                self.repository.save_game_state(self.game_state)
                break

    def check_winner(self):
        """
           Purpose:
               Determines if there is a winner by analyzing all possible directions on the board.

           Arguments:
               self: Refers to the instance of the GameService class.

           Returns:
               bool: True if a winner is found, False otherwise.

        horizontal right (0, 1)
        vertical down (1, 0)
        diagonal down right (1, 1)
        diagonal down left (1, -1)
        """
        for row in range(6):
            for col in range(7):
                if self.game_state.board[row][col] is not None:
                    if self.check_direction(row, col, 1, 0) or \
                        self.check_direction(row, col, 0, 1) or \
                        self.check_direction(row, col, 1, 1) or \
                        self.check_direction(row, col, 1, -1):
                        return True
        return False

    def check_direction(self, row, col, d_row, d_col):
        """
        Purpose:
            Checks for 4 consecutive pieces in a specific direction
            starting from a given position.

        Arguments:
            row: (int) Starting row index.
            col: (int) Starting column index.
            d_row: (int) Row direction (1 for down, -1 for up)
            d_col: (int) Column direction (1 for right, -1 for left.)

        Returns:
            bool: True if 4 consecutive pieces are found in the specified direction, False otherwise.
        """

        piece = self.game_state.board[row][col]
        for i in range(1, 4):
            r, c = row + i * d_row, col + i * d_col
            if r < 0 or r >= 6 or c < 0 or c >= 7 or self.game_state.board[r][c] != piece:
                return False
        return True

    def ai_move(self):
        """
           Purpose:
               Makes the AI  move by attempting to block the opponent or secure a win;
               otherwise, selects a random valid move.

           Arguments:
               self: Refers to the instance of the GameService class.

           Returns:
               int: The column index where the AI decides to play.
           """
        # Check for a winning move
        for col in range(7):
            if self.can_win(col, 'O'):
                return col

        # Block the human player if they can win in the next move
        for col in range(7):
            if self.can_win(col, 'X'):
                return col

        # Pick a random move
        return self.random_move()

    def can_win(self, column, player):
        """
            Purpose:
                Simulates placing a piece in a column to check if it would lead to a win
                for a given player.

            Arguments:
                self: Refers to the instance of the GameService class.
                column: (int) The column to test.
                player: (str) The player ('X' or 'O') for whom the win is being checked.

            Returns:
                bool: True if the player can win by playing in the specified column, False otherwise.
            """
        for row in reversed(self.game_state.board):
            if row[column] is None:
                row[column] = player
                if self.check_winner():
                    row[column] = None  # Undo the move
                    return True
                row[column] = None  # Undo the move
                break
        return False

    def random_move(self):
        """
           Purpose:
               Selects a random valid column for the AI to play in.

           Arguments:
               self: Refers to the instance of the GameService class.

           Returns:
               int: The column index where the AI randomly decides to play.
           """

        valid_columns = [col for col in range(7) if self.game_state.board[0][col] is None]
        return random.choice(valid_columns)