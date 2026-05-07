class Character:
    def __init__(self, name, health, attack):
        self.name = name
        self.health = health
        self.attack = attack

    def is_alive(self):
        return self.health > 0

class Player(Character):
    def __init__(self, name, health, attack):
        super().__init__(name, health, attack)

    def attack_enemy(self, enemy):
        enemy.health -= self.attack

class Enemy(Character):
    def __init__(self, name, health, attack):
        super().__init__(name, health, attack)

    def attack_player(self, player):
        player.health -= self.attack

class Game:
    def __init__(self, player, enemy):
        self.player = player
        self.enemy = enemy

    def start_game(self):
        while self.player.is_alive() and self.enemy.is_alive():
            print(f"{self.player.name} health: {self.player.health}, {self.enemy.name} health: {self.enemy.health}")
            self.player.attack_enemy(self.enemy)
            if self.enemy.is_alive():
                self.enemy.attack_player(self.player)
        if self.player.is_alive():
            print(f"{self.player.name} wins!")
        else:
            print(f"{self.enemy.name} wins!")

player = Player("Player", 100, 20)
enemy = Enemy("Enemy", 80, 15)
game = Game(player, enemy)
game.start_game()

class Magic:
    def __init__(self, name, damage):
        self.name = name
        self.damage = damage

    def cast(self, enemy):
        enemy.health -= self.damage

class Fireball(Magic):
    def __init__(self):
        super().__init__("Fireball", 30)

class Lightning(Magic):
    def __init__(self):
        super().__init__("Lightning", 40)

fireball = Fireball()
lightning = Lightning()

class PlayerWithMagic(Player):
    def __init__(self, name, health, attack):
        super().__init__(name, health, attack)
        self.magic = [fireball, lightning]

    def cast_magic(self, enemy, magic):
        magic.cast(enemy)

player_with_magic = PlayerWithMagic("PlayerWithMagic", 100, 20)
enemy = Enemy("Enemy", 80, 15)
game = Game(player_with_magic, enemy)

while player_with_magic.is_alive() and enemy.is_alive():
    print(f"{player_with_magic.name} health: {player_with_magic.health}, {enemy.name} health: {enemy.health}")
    for i, magic in enumerate(player_with_magic.magic):
        print(f"{i+1}. {magic.name} - damage: {magic.damage}")
    choice = int(input("Choose magic to cast: ")) - 1
    player_with_magic.cast_magic(enemy, player_with_magic.magic[choice])
    if enemy.is_alive():
        enemy.attack_player(player_with_magic)
if player_with_magic.is_alive():
    print(f"{player_with_magic.name} wins!")
else:
    print(f"{enemy.name} wins!")