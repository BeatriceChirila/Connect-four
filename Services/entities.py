class GameState:
    def __init__(self):
        """
        Purpose:
            Initializes the game state with an empty board, sets the current player to 'X',
            and initializes the winner as None.

        Arguments:
            self: Refers to the instance of the GameState class.

        Returns:
            None

        Initializes:
            - self.board: A 6x7 grid filled with None to represent an empty board.
            - self.current_player: A string, starting with 'X'.
            - self.winner: A None value indicating no winner at the start.
        """

        self.board = []
        for _ in range(6):
            row = []
            for _ in range(7):
                row.append(None)
            self.board.append(row)
        self.current_player = 'X'
        self.winner = None

    def switch_player(self):
        """
           Purpose:
               Switches the current player between 'X' and 'O'.

           Arguments:
               self: Refers to the instance of the GameState class.

           Returns:
               None

           Side Effects:
               - Toggles the value of self.current_player:
                   - If current player is 'X', changes to 'O'.
                   - If current player is 'O', changes to 'X'.
           """
        if self.current_player == 'X':
            self.current_player = 'O'
        else:
            self.current_player = 'X'

    def set_winner(self, winner):
        """
            Purpose:
                Sets the winner of the game.

            Arguments:
                self: Refers to the instance of the GameState class.
                winner: (str) The winner of the game ('X' or 'O').

            Returns:
                None

            Side Effects:
                - Updates self.winner with the given winner argument.
            """
        self.winner = winner