Land of Devil 2
A Python-based RPG game built with Pygame, featuring exploration, random enemy encounters, and turn-based battles.
This project consists of two main scripts: the_Land_of_Devil_2.py (world exploration) and battlescript.py (combat system).

 Features
- Start Menu: Create a new save file or load an existing one.
- Exploration: Move your character across a large map with collision detection.
- Enemies: 10 preset enemies with random movement patterns.
- Battle System: Turn-based combat with dice rolls influencing attack, healing, and maneuver outcomes.
- Persistence: Player stats (damage, health, money, XP) are saved in text files.
- Graphics: Custom sprites for player, enemies, and map layout
 Gameplay
- Start Menu
- New Game → Creates a save file with default stats (damage=10, health=100, money=0, xp=0).
- Load Game → Loads existing save file.
- Quit → Exits the game.
- Exploration
- Move with WASD.
- Press E to enter the shop.
- Press Q to quit.
- Collision detection prevents walking through walls.
- Camera follows the player to keep them centered.
- Battle System
- Triggered when colliding with an enemy.
- Dice rolls determine attack/heal effectiveness.
- Actions:
- Attack
- Heal
- Maneuver (+1 dice bonus next turn)
- Mercy (skip turn)
- Escape combat
- Victory grants gold and XP.
- Defeat ends the game.
 Requirements
- Python 3.8+
- Pygame (pip install pygame)
