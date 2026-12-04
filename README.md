# Crystal Quest

Python Game Development Assignment | Centennial College | Dr. Ayesha Manzer

Group: Hassen, Ruderveer Singh, Swayam

## Overview and rules
Collect ten cyan crystals (10 points each) to win. Avoid red chasing enemies and orange horizontal patrollers. You begin with three lives; touching an enemy costs one life and grants 1.5 seconds of temporary protection. Green health packs restore one life, up to three. Every 30 points increases enemy speed and adds a chaser at the corner farthest from the player. Losing all lives ends the game. If both end conditions occur in one update, losing takes priority. Crystals respawn away from the player.

## Setup and run
Use Python 3.10 or newer with Tkinter installed. On Windows, the standard python.org installer normally includes Tcl/Tk. On Debian/Ubuntu, install `python3-tk` if needed. No third-party packages or external assets are required. In a terminal opened in the project folder:

```sh
python main.py
```

On Windows, `py main.py` also works when the Python launcher is installed. Run `python -m tkinter` to check Tkinter installation.

## Controls
- WASD or arrow keys: move.
- Enter: start from menu or restart after a win/loss.
- P: pause/resume.
- Escape: return to menu.
- On-screen buttons: start/restart, instructions, pause/resume, menu, exit.

## Classes and architecture
| Class | Responsibility |
|---|---|
| Player | Movement, boundaries, protected score/health and damage cooldown |
| GameObject | Abstract interface, position, radius, collision detection, circle drawing |
| Crystal | Adds score and disappears on contact; animated highlight |
| HealthPack | Restores health when needed |
| Enemy | Abstract intermediate class sharing enemy damage behaviour and speed |
| Chaser | Moves toward the player |
| Patroller | Moves horizontally and reverses at boundaries |
| Game | Owns player and objects, manages difficulty, spawning, collisions and end states |
| GameApp | Tkinter widgets, keyboard input, timed updates and rendering |

```mermaid
classDiagram
GameObject <|-- Crystal
GameObject <|-- HealthPack
GameObject <|-- Enemy
Enemy <|-- Chaser
Enemy <|-- Patroller
Game *-- Player
Game *-- GameObject
GameApp *-- Game
```

## Four OOP principles
**Encapsulation:** `Player` stores `__health`, `__score` and `__cooldown` privately. Read-only properties expose health and score; `damage()`, `heal()` and `add_score()` control changes. Negative and non-integer score increments are rejected, health is capped, and cooldown prevents repeated instant damage.

**Inheritance:** `Crystal`, `HealthPack` and `Enemy` inherit from `GameObject`. `Chaser` and `Patroller` inherit from `Enemy` and reuse its collision interaction. The shared `touches()` method avoids repeating collision math.

**Polymorphism:** `Game.update()` calls `obj.update()` and `obj.interact()` on different objects in the same list. Crystals increase points, packs heal and enemies damage the player. Chasers and patrollers override `update()` with different movement. `GameApp.render()` calls `obj.draw()` without needing to know its concrete class.

**Abstraction:** `GameObject(ABC)` declares `update`, `interact` and `draw` with `@abstractmethod`. Concrete subclasses must implement the interface. `Enemy` remains abstract until its subclasses supply movement and drawing. This lets the game engine work through a common interface.

## Testing
Run `python -m unittest discover -s tests -v`. The tests exercise movement, diagonal speed, boundaries, score validation, health limits, damage cooldown, collision, respawning, enemy behaviour, difficulty, pause, win/loss, restart, inheritance and abstraction. The revised implementation passed 21 automated tests, including invalid score types, cooldown expiration, full-health packs, multiple level transitions, safe enemy spawning, inactive states and simultaneous win/loss priority. A graphical smoke test was also run under a virtual Linux display during preparation; the group should play through the game on its own machines before submission.

## Files
- `main.py`: graphical interface and game loop.
- `game.py`: game state and rules.
- `player.py`: player movement and statistics.
- `objects.py`: abstract and concrete game objects.
- `settings.py`: shared constants.
- `tests/test_game.py`: automated tests.
- `requirements.txt`: dependency information.

## Group contribution plan (not yet verified)
| Member | Proposed programming responsibility |
|---|---|
| Hassen | Review and improve the interface, controls and game-state transitions; test menu and pause |
| Ruderveer Singh | Review and improve Player and Game rules, score, health and collision tests |
| Swayam | Review and improve object behaviours, enemy movement and OOP tests |

The initial implementation was AI-assisted. Each member must make and document genuine programming changes, review the complete code, and record actual commits and contributions here before submission. Follow the instructor's AI-use rules.

## Limitations
The game uses keyboard input, a fixed-size window and local single-player gameplay. It does not save progress. Windows keyboard behaviour and a complete human playthrough still need group verification.

## Development and verification
See `docs/GAME_DESIGN.md` for the original game plan, `docs/TEST_RESULTS.txt` for executed automated checks, and `docs/MANUAL_TESTS.md` for the group playthrough checklist.
