class Player:
    def __init__(self, name):
        self.name = name

class Team:
    def __init__(self):
        self.players = []

    def add_player(self, player):
        self.players.append(player)

    def display(self):
        for player in self.players:
            print("Player Name:", player.name)

p1 = Player("Virat")
p2 = Player("Rohit")
p3 = Player("Dhoni")

t1 = Team()

t1.add_player(p1)
t1.add_player(p2)
t1.add_player(p3)

t1.display()