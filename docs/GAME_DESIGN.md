# Crystal Quest — design plan

Objective: gather ten crystals while surviving increasingly difficult enemy encounters. Each crystal awards ten points. Three starting lives, temporary invulnerability after damage, and restorative health packs make the game a balance between risk and reward. The game ends at 100 points or zero lives; loss takes priority if both conditions occur together.

Controls: WASD or arrows for movement, P to pause, Escape to return to menu, Enter to start/restart. Buttons provide alternate access to menus and exit.

Architecture: GameApp handles the Tkinter display and input. Game owns the game state, Player and a list of GameObject instances. Player encapsulates score, health and cooldown. GameObject defines abstract update, interact and draw methods. Crystal and HealthPack implement collection behaviour; Enemy provides shared damage behaviour; Chaser and Patroller implement distinct movement. See README for the class diagram.

Design decisions: use standard-library Tkinter and generated canvas graphics to avoid external dependencies; separate game rules from rendering to allow automated testing. Use a seeded random generator for repeatable tests. This is an AI-assisted design/implementation; actual group work and instructor approval must be documented separately.
