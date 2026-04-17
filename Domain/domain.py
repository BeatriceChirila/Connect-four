from Services.services import *

from UI.ui import *


def main():
    game_service = GameService()
    game_ui = GameUI(game_service)

    game_ui.display_welcome_message()

    while not game_service.is_game_over():
        game_ui.display_board(game_service.get_board())
        column = game_ui.get_player_move()
        game_service.play_move(column)

    game_ui.display_board(game_service.get_board())
    game_ui.display_winner(game_service.get_winner())


if __name__ == "__main__":
    main()