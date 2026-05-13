from application.game_service import GameService #GameService is the class name.
from infrastructure.console_logger import ConsoleLogger 
from interfaces.cli import CLI
from domain.dice import Dice

def main():
    #game = GameService(dice,logger)
    
    logger = ConsoleLogger()
    cli=CLI()
    dice = Dice()

    game = GameService(dice,logger)
    game2 = GameService(dice,logger)


    result = game.play()

    cli.show(result)

    result = game2.play()

    cli.show(result)

if __name__ == "__main__":
    main()
    