#from domain.dice import Dice

class GameService:
    #def __init__(self,logger):
    #    self.dice = Dice()
    #    self.logger = logger

    def __init__(self,dice,logger):
        self.dice = dice
        self.logger = logger

    def play(self):
        result = self.dice.roll()

        if result == 6:
            message = "You win!"
        else:
            message = f"You rolled {result}"

        self.logger.log(message)

        return message