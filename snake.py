import tkinter as tk
import random


class Game:
    def __init__(self):
        self.SQUARES = 17
        self.SIZE = 40

        self.window = tk.Tk();

        self.score = 0
        self.score_label = tk.Label(master=self.window)
        self.score_label.config(text=f"Score: {self.score}", height=1, font=("Helvetica", 20), bg="#1a1a1a", fg = "#e3ffe7", padx=2, pady=2)
        self.score_label.grid(column=0, row=0, sticky="ew")

        self.canvas = tk.Canvas(master=self.window);
        self.canvas.config(background="black", width=(self.SQUARES*self.SIZE), height=(self.SQUARES*self.SIZE))
        self.canvas.grid(column=0, row=1)


        self.restart_button = tk.Button(master=self.window, command=self.restart, text="Restart")
        self.restart_button.config(font=("Helvetica", 20),fg="#1a1a1a", padx=2, pady=2)
        self.restart_button.grid(column=0, row=2, sticky="ew")


        self.canvas.bind("<Up>", self.on_key_press)
        self.canvas.bind("<Down>", self.on_key_press)
        self.canvas.bind("<Left>", self.on_key_press)
        self.canvas.bind("<Right>", self.on_key_press)
        self.canvas.focus_set()

        self.timer = None
        
        self.initiallise()

    def play(self):
            self.check_eaten()
            self.update_snake(self.direction)

            self.check_wall()
            if self.over:
                return
            self.check_self()
            if self.over:
                return

            self.draw_background()
            self.draw_apple()
            self.draw_snake()
            self.turned = False
            self.timer = self.window.after(150, self.play)
    
    def initiallise(self):
        self.score = 0
        self.refresh_score()
        self.Snake = [[4, 7]]
        self.Apple = [12, 7]
        self.over = False
        self.direction = "still"
        self.turned = False
        self.draw_background()
        self.draw_apple()
        self.draw_snake()
        self.play()

    def on_key_press(self, event):
        if self.turned:
            return
        else:
            old = self.direction
            if old == "up":
                if event.keysym == "Up":
                    self.direction = "up"
                elif event.keysym == "Left":
                    self.direction = "left"
                elif event.keysym == "Right":
                    self.direction = "right"
            elif self.direction == "down":
                if event.keysym == "Down":
                    self.direction = "down"
                elif event.keysym == "Left":
                    self.direction = "left"
                elif event.keysym == "Right":
                    self.direction = "right"
            elif old == "left":
                if event.keysym == "Up":
                    self.direction = "up"
                elif event.keysym == "Down":
                    self.direction = "down"
                elif event.keysym == "Left":
                    self.direction = "left"
            elif old == "right":
                if event.keysym == "Up":
                    self.direction = "up"
                elif event.keysym == "Down":
                    self.direction = "down"
                elif event.keysym == "Right":
                    self.direction = "right"
            else:
                if event.keysym == "Up":
                    self.direction = "up"
                elif event.keysym == "Down":
                    self.direction = "down"
                elif event.keysym == "Left":
                    self.direction = "left"
                elif event.keysym == "Right":
                    self.direction = "right"
            self.turned = old != self.direction


    def update_snake(self, dir):
        if len(self.Snake) > 1:
            for i in range(1, len(self.Snake)):
                x = len(self.Snake) -i
                y = x - 1
                self.Snake[x] = self.Snake[y].copy()


        if dir == "up":
            self.Snake[0][1] -= 1
        elif dir == "down":
            self.Snake[0][1] += 1
        elif dir == "left":
            self.Snake[0][0] -= 1
        elif dir == "right":
            self.Snake[0][0] += 1
        

    def draw(self, x, y, colour):
        x1 = x*self.SIZE
        x2 = x1 + self.SIZE
        y1 = y*self.SIZE
        y2 = y1 + self.SIZE
        self.canvas.create_rectangle(x1, y1, x2, y2, fill=colour)

    def draw_snake(self):
        self.draw(self.Snake[0][0], self.Snake[0][1], "#007a00") 
        for i in range(1, len(self.Snake)):
            self.draw(self.Snake[i][0], self.Snake[i][1], "#009400")    

    def draw_background(self):
       self.canvas.delete("all")
       for i in range(self.SQUARES): #for each row
           for j in range(self.SQUARES): #for each box in the row
                if i % 2 == 0:
                    if j % 2 == 0:
                        self.draw(i, j, "#1a1a1a")
                    else:
                        self.draw(i, j, "#1b1c1c")
                else:
                    if j % 2 == 0:
                        self.draw(i, j, "#1b1c1c")
                    else:
                        self.draw(i, j, "#1a1a1a")
    
    def draw_apple(self):
        self.draw(self.Apple[0], self.Apple[1], "#ba0c00")

    def check_eaten(self):
        snakex, snakey = self.Snake[0]
        applex, appley = self.Apple

        if snakex == applex and snakey == appley:
            self.Snake.append([0, 0])
            self.score += 1
            self.refresh_score()
            self.generate_apple()

    def check_wall(self):
        headx, heady = self.Snake[0]
        if headx < 0 or headx >= self.SQUARES or heady < 0 or heady >= self.SQUARES:
                self.over = True
    
    def check_self(self):
        headx, heady = self.Snake[0]
        for i in range (1, len(self.Snake)):
            x, y = self.Snake[i]
            if headx == x and heady == y:
                self.over = True
    
    def generate_apple(self):
        not_random = True
        while not_random:
            not_random = False
            randx = random.randint(0, self.SQUARES-1)
            randy = random.randint(0, self.SQUARES-1)
            for i in range(len(self.Snake)):
                x, y = self.Snake[i]
                if randx == x and randy == y:
                    not_random = True      
        
        self.Apple = [randx, randy]

    def refresh_score(self):
        self.score_label.config(text=f"Score: {self.score}")

    def restart(self):
        self.timer = None
        self.initiallise()


    def run(self):
        self.window.mainloop()