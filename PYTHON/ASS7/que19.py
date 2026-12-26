class Player:
    def __init__(self, name):
        self.name = name


class Team(Player):
    def __init__(self, name):
        super().__init__(name)
        self.players = []

    def add_player(self, player):
        self.players.append(player)

    def display(self):
        print("Team Members:")
        for player in self.players:
            print(player.name)


# Creating team
t = Team("Team A")

# Adding players
t.add_player(Player("Rahul"))
t.add_player(Player("Amit"))
t.add_player(Player("Priya"))

# Display team members
t.display()