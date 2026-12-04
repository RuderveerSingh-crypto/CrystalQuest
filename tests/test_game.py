import unittest
from game import Game
from player import Player
from objects import GameObject, Crystal, HealthPack, Enemy, Chaser, Patroller
from settings import WIDTH, HEIGHT

class GameTests(unittest.TestCase):
    def setUp(self):
        self.game=Game(42)
        self.game.start()
        self.p=self.game.player

    def test_abstract(self):
        with self.assertRaises(TypeError): GameObject(0,0,1)
        with self.assertRaises(TypeError): Enemy(0,0,1)

    def test_inheritance(self):
        self.assertIsInstance(Chaser(0,0,1),Enemy)
        self.assertIsInstance(Patroller(0,0,1),GameObject)

    def test_score_validation(self):
        with self.assertRaises(ValueError): self.p.add_score(-1)
        with self.assertRaises(AttributeError): self.p.score=99
        self.assertEqual(self.p.score,0)

    def test_health(self):
        self.p.damage(); self.p.damage()
        self.assertEqual(self.p.health,2)
        self.p.heal(); self.p.heal()
        self.assertEqual(self.p.health,3)

    def test_movement(self):
        x=self.p.x; self.p.update({'right'},0.1)
        self.assertGreater(self.p.x,x)
        self.p.update({'right','down'},100)
        self.assertEqual(self.p.x,WIDTH-self.p.radius)
        self.assertEqual(self.p.y,HEIGHT-self.p.radius)

    def test_diagonal(self):
        import math
        x,y=self.p.x,self.p.y
        self.p.update({'w','d'},0.1)
        self.assertAlmostEqual(math.hypot(self.p.x-x,self.p.y-y),23)

    def test_polymorphism(self):
        self.p.damage()
        objects=[Crystal(0,0),HealthPack(0,0),Chaser(0,0,1)]
        self.assertEqual([o.interact(self.p) for o in objects],[True,True,False])
        self.assertEqual((self.p.score,self.p.health),(10,3))

    def test_enemy_movement(self):
        c=Chaser(0,0,50); c.update(self.p,1,1)
        self.assertGreater(c.x,0); self.assertGreater(c.y,0)
        e=Patroller(WIDTH-17,100,100); e.update(self.p,1,1)
        self.assertEqual(e.direction,-1)
        self.assertEqual(e.y,100)

    def test_collision_and_replacement(self):
        self.game.objects=[Crystal(self.p.x,self.p.y)]
        self.game.update(set(),0)
        self.assertEqual(self.p.score,10)
        self.assertEqual(sum(isinstance(o,Crystal) for o in self.game.objects),3)

    def test_pause(self):
        self.game.toggle_pause(); x=self.p.x
        self.game.update({'d'},1)
        self.assertEqual(self.p.x,x)
        self.game.toggle_pause(); self.assertEqual(self.game.state,'playing')

    def test_difficulty(self):
        self.p.add_score(30); self.game.update(set(),0)
        self.assertEqual(self.game.level,2)
        self.assertEqual(sum(isinstance(o,Chaser) for o in self.game.objects),2)

    def test_win_restart(self):
        self.p.add_score(90)
        self.game.objects=[Crystal(self.p.x,self.p.y)]
        self.game.update(set(),0)
        self.assertEqual(self.game.state,'won')
        self.game.start(); self.assertEqual(self.game.player.score,0)
        self.assertEqual(self.game.state,'playing')

    def test_lose(self):
        self.game.objects=[Chaser(self.p.x,self.p.y,0)]
        for _ in range(3): self.game.update(set(),1.6)
        self.assertEqual(self.game.state,'lost')
        self.assertEqual(self.p.health,0)

    def test_safe_spawns(self):
        import math
        for o in self.game.objects:
            if isinstance(o,(Crystal,HealthPack)):
                self.assertGreater(math.hypot(o.x-self.p.x,o.y-self.p.y),110)

    def test_invalid_score_types(self):
        for value in (1.5, True, float('nan'), '10'):
            with self.assertRaises(ValueError):
                self.p.add_score(value)
        self.assertEqual(self.p.score, 0)

    def test_damage_cooldown_expires(self):
        self.p.damage()
        self.p.update(set(), 1.5)
        self.p.damage()
        self.assertEqual(self.p.health, 1)

    def test_full_health_pack_remains(self):
        pack = HealthPack(self.p.x, self.p.y)
        self.assertFalse(pack.interact(self.p))
        self.assertEqual(self.p.health, 3)

    def test_multiple_level_transitions(self):
        self.p.add_score(60)
        self.game.update(set(), 0)
        self.assertEqual(self.game.level, 3)
        self.assertEqual(sum(isinstance(o, Chaser) for o in self.game.objects), 3)

    def test_enemy_spawn_away_from_player(self):
        import math
        self.p.x, self.p.y = 25, 25
        self.game.spawn_chaser()
        enemy = self.game.objects[-1]
        self.assertGreater(math.hypot(enemy.x-self.p.x, enemy.y-self.p.y), 500)

    def test_inactive_states(self):
        for state in ('menu', 'instructions', 'paused', 'won', 'lost'):
            self.game.state = state
            x = self.p.x
            self.game.update({'right'}, 1)
            self.assertEqual(self.p.x, x)

    def test_loss_priority(self):
        self.p.damage()
        self.p.update(set(), 2)
        self.p.damage()
        self.p.update(set(), 2)
        self.p.add_score(90)
        self.game.objects = [Crystal(self.p.x, self.p.y), Chaser(self.p.x, self.p.y, 0)]
        self.game.update(set(), 0)
        self.assertEqual(self.game.state, 'lost')

if __name__=='__main__': unittest.main()
