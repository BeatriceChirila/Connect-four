import unittest
from Services.services import GameService
from Services.entities import GameState


class TestGameService(unittest.TestCase):

    def setUp(self):
        self.service = GameService()

    def test_switch_player(self):
        """Test switching players."""
        self.assertEqual(self.service.game_state.current_player, 'X')
        self.service.game_state.switch_player()
        self.assertEqual(self.service.game_state.current_player, 'O')
        self.service.game_state.switch_player()
        self.assertEqual(self.service.game_state.current_player, 'X')

    def test_play_move(self):
        """Test playing a move updates the board and switches players."""
        self.service.play_move(0)
        self.assertEqual(self.service.game_state.board[5][0], 'X')
        self.assertEqual(self.service.game_state.current_player, 'O')

    def test_check_winner_horizontal(self):
        """Test horizontal winning condition."""
        for col in range(4):
            self.service.play_move(col)
            self.service.game_state.switch_player()
        self.assertTrue(self.service.check_winner())
        self.assertEqual(self.service.game_state.winner, 'X')

    def test_check_winner_vertical(self):
        """Test vertical winning condition."""
        for _ in range(4):
            self.service.play_move(0)
            self.service.game_state.switch_player()
        self.assertTrue(self.service.check_winner())
        self.assertEqual(self.service.game_state.winner, 'X')

    def test_check_winner_diagonal(self):
        """Test diagonal winning condition."""
        moves = [(5, 0), (4, 1), (3, 2), (2, 3)]
        for row, col in moves:
            self.service.game_state.board[row][col] = 'X'
        self.assertTrue(self.service.check_winner())

    def test_ai_move_blocks(self):
        """Test AI blocks a winning move."""
        self.service.game_state.board[5][3] = 'X'
        self.service.game_state.board[4][3] = 'X'
        self.service.game_state.board[3][3] = 'X'
        move = self.service.ai_move()
        self.assertEqual(move, 3)

    def test_ai_move_random(self):
        """Test AI makes a valid random move when no immediate win/block is needed."""
        move = self.service.ai_move()
        self.assertIn(move, range(7))
        self.assertIsNone(self.service.game_state.board[0][move])

    def test_board_full(self):
        """Test board full condition."""
        self.service.game_state.board = [['X' if (row + col) % 2 == 0 else 'O'
                                          for col in range(7)] for row in range(6)]
        self.assertTrue(self.service.board_full())
        self.assertTrue(self.service.is_game_over())

    def test_can_win(self):
        """Test if a player can win in a specific column."""
        self.service.game_state.board[5][3] = 'X'
        self.service.game_state.board[4][3] = 'X'
        self.service.game_state.board[3][3] = 'X'
        self.assertTrue(self.service.can_win(3, 'X'))
        self.assertFalse(self.service.can_win(2, 'X'))
