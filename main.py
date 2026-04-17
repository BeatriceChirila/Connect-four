from Repository.repositories import GameRepository
from Services.services import GameService
from UI.ui import GameUI

def main():
    repo = GameRepository()
    service = GameService()
    ui = GameUI(service)

    ui.display_welcome_message()

    while not service.is_game_over():
        ui.display_board(service.get_board())
        
        # human 
        if service.game_state.current_player == 'X':
            column = ui.get_player_move()
            service.play_move(column)
        
        # ai
        else:
            print("AI is thinking...")
            ai_column = service.ai_move()
            service.play_move(ai_column)

    # game over
    ui.display_board(service.get_board())
    ui.display_winner(service.get_winner())

if __name__ == "__main__":
    main()