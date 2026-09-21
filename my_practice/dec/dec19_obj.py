class Player:
    """Simple player class"""
    # def __init__(self, health=100, score=0, level=1):
    def __init__(self, health, score, level=0):
        self.health = health
        self.score = score
        self.level = level
player1 = Player(100,10)
print(f"This player has {player1.health} health, a score of {player1.score} and level at {player1.level}")
player1.health -= 10
player1.score += 25
player1.level += 1
print(f"This player has {player1.health} health, a score of {player1.score} and level at {player1.level}")