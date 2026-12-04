"""Tkinter interface and game loop. Run: python main.py"""
import tkinter as tk
import time
from game import Game
from settings import WIDTH, HEIGHT, TARGET, MAX_HEALTH

class GameApp:
    def __init__(self, root):
        self.root=root
        root.title('Crystal Quest')
        root.resizable(False,False)
        root.configure(bg='#101b2d')
        self.game=Game()
        self.keys=set()
        self.hud=tk.Label(root,bg='#101b2d',fg='#e8f4ff',font=('Arial',13,'bold'),pady=12)
        self.hud.pack(fill='x')
        self.canvas=tk.Canvas(root,width=WIDTH,height=HEIGHT,bg='#15243a',highlightthickness=0)
        self.canvas.pack()
        self.buttons=tk.Frame(root,bg='#101b2d',pady=10)
        self.buttons.pack(fill='x')
        for label, action in [('Start / Restart',self.start),('Instructions',self.instructions),('Pause / Resume',self.pause),('Menu',self.menu),('Exit',root.destroy)]:
            tk.Button(self.buttons,text=label,command=action,bg='#253b55',fg='white',activebackground='#375775',activeforeground='white',relief='flat',padx=12,pady=6,takefocus=False).pack(side='left',padx=7)
        root.bind('<KeyPress>',self.key_down)
        root.bind('<KeyRelease>',lambda e:self.keys.discard(e.keysym.lower()))
        root.bind('<FocusOut>',lambda e:self.keys.clear())
        self.last=time.monotonic()
        self.tick()

    def key_down(self,event):
        key=event.keysym.lower()
        if key not in self.keys:
            if key=='p': self.pause()
            elif key=='escape': self.menu()
            elif key=='return' and self.game.state in ('menu','won','lost'): self.start()
        self.keys.add(key)

    def start(self):
        self.keys.clear()
        self.game.start()
        self.root.focus_set()

    def menu(self):
        self.game.state='menu'
        self.keys.clear()

    def instructions(self):
        self.game.state='instructions'
        self.keys.clear()

    def pause(self):
        self.game.toggle_pause()
        self.keys.clear()
        self.root.focus_set()

    def tick(self):
        now=time.monotonic()
        dt=min(now-self.last,0.05)
        self.last=now
        self.game.update(self.keys,dt)
        self.render()
        self.root.after(16,self.tick)

    def render(self):
        c=self.canvas
        c.delete('all')
        p=self.game.player
        self.hud.config(text=f'CRYSTAL QUEST     |     SCORE {p.score:03d} / {TARGET}     |     HEALTH {p.health}/{MAX_HEALTH}     |     LEVEL {self.game.level}')
        for x in range(0,WIDTH,40): c.create_line(x,0,x,HEIGHT,fill='#1d3047')
        for y in range(0,HEIGHT,40): c.create_line(0,y,WIDTH,y,fill='#1d3047')
        if self.game.state in ('playing','paused','won','lost'):
            for obj in self.game.objects: obj.draw(c)
            r=p.radius
            c.create_oval(p.x-r,p.y-r,p.x+r,p.y+r,fill='#9baeff' if not p.protected else '#657699',outline='white',width=2)
            c.create_oval(p.x-4,p.y-4,p.x+4,p.y+4,fill='white',outline='')
        screens={
            'menu':('CRYSTAL QUEST','Collect. Dodge. Survive.\n\nReach 100 points to win.\nPress Enter or select Start.'),
            'instructions':('HOW TO PLAY','WASD / Arrow keys: Move\nCyan diamonds: +10 points\nRed enemies chase; orange enemies patrol\nGreen crosses restore one life\nP: Pause   |   Esc: Menu\nCollect 10 crystals before losing 3 lives.'),
            'paused':('PAUSED','Press P or Pause / Resume to continue.'),
            'won':('YOU WIN!',f'Final score: {p.score}\nPress Enter to play again.'),
            'lost':('GAME OVER',f'Final score: {p.score}\nPress Enter to try again.')}
        if self.game.state in screens:
            title,body=screens[self.game.state]
            c.create_rectangle(95,95,WIDTH-95,HEIGHT-95,fill='#101b2d',outline='#41637c',width=2)
            c.create_text(WIDTH/2,155,text=title,fill='#56e8d2',font=('Arial',30,'bold'))
            c.create_text(WIDTH/2,280,text=body,fill='#e5edf9',font=('Arial',15),justify='center',width=560)

if __name__=='__main__':
    root=tk.Tk()
    GameApp(root)
    root.mainloop()
