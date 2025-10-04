from tkinter import *
import random

def next_turn(row,column):
	global player 
	
	if buttons[row][column]["text"] == "" and check_winner() is False:
		
		if player == players[0]:
			buttons[row][column]["text"] = player
			
			if check_winner() is False:
				player = players[1]
				turn.config(text= (players[1] +" Turn's"))
				
			elif check_winner() is True:
				turn.config(text= (players[0] +" Wins :"))
				
			elif check_winner() == "tie":
				turn.config(text="Tie :")
				
		else:
			buttons[row][column]["text"] = player
			
			if check_winner() is False:
				player = players[0]
				turn.config(text= (players[0] +" Turn's"))
				
			elif check_winner() is True:
				turn.config(text= (players[1] +" Wins :"))
				
			elif check_winner() == "tie":
				turn.config(text="Tie :")
				
			
def check_winner():
	for row in range(3):
		if buttons[row][0]["text"] == buttons[row][1]["text"] == buttons[row][2]["text"] != "":
			buttons[row][0].config(bg="#0ff736")
			buttons[row][1].config(bg="#0ff736")
			buttons[row][2].config(bg="#0ff736")
			return True
			
	for column in range(3):
		if buttons[0][column]["text"] == buttons[1][column]["text"] == buttons[2][column]["text"] != "":
			buttons[0][column].config(bg="#0ff736")
			buttons[1][column].config(bg="#0ff736")
			buttons[2][column].config(bg="#0ff736")
			return True
		
	if buttons[0][0]["text"] == buttons[1][1]["text"] == buttons[2][2]["text"] != "":
		buttons[0][0].config(bg="#0ff736")
		buttons[1][1].config(bg="#0ff736")
		buttons[2][2].config(bg="#0ff736")
		return True
		
	elif buttons[0][2]["text"] == buttons[1][1]["text"] == buttons[2][0]["text"] != "":
		buttons[0][2].config(bg="#0ff736")
		buttons[1][1].config(bg="#0ff736")
		buttons[2][0].config(bg="#0ff736")
		return True
		
	elif empty_spaces() is False:
		for row in range(3):
			for column in range(3):
				buttons[row][column].config(bg="#f78f0f")
		return "tie"
		
	else:
		return False			
	
def empty_spaces():
	spaces = 9
	
	for row in range(3):
		for column in range(3):
			if buttons[row][column]["text"] != "":
				spaces -= 1
				
	if spaces == 0:
		return False
		
	else:
		return True
	
def new_game():
	global player
	
	player = random.choice(players)
	turn.config(text= (player +" Turn's"))
	
	for row in range(3):
		for column in range(3):
			buttons[row][column].config(text="", bg="#633b3b")
	
window = Tk()
window.config(bg="#A1662F")
window.geometry("400x550")
window.minsize(400, 500)

title = Label(window,text="Tic Tac Toe",font=("Bold",25),bg="#8B4500",fg="white",bd=8,relief=RIDGE)
title.pack()

players = ["X","O"]
player = random.choice(players)

buttons = [["0","0","0"],
                    ["0","0","0"],
                    ["0","0","0"]]
turn = Label(window,text= player + " Turn's",font=("consolas",20),pady=20,bg="black",fg="lime",padx=50)
turn.pack(side=TOP)

reset = Button(window, text="Restart",font=("consolas",10),command=new_game,relief=GROOVE, bd=10,bg="#0ff7f3")
reset.pack(side=TOP)

space_Label = Label(window,text="",height=1,bg="#A1662F").pack()

frame = Frame(window)
frame.pack(fill="both", padx=50)
frame.rowconfigure((0,1,2), uniform="a", weight=1)
frame.columnconfigure((0,1,2), uniform="a", weight=1)

for row in range(3):
	for column in range(3):
		buttons[row][column] = Button(frame, text="", font=("Arial",35),command=lambda row=row,column=column: next_turn(row, column),bg="#633b3b",relief=GROOVE,fg="white")
		buttons[row][column].grid(row=row,column=column, sticky="nesw")

credit_label = Label(window, text="By:\n Navjot Studios",bg="#633b3b",fg="lime")
credit_label.place(relx=0.98 , rely=0.9, anchor= "ne")
window.mainloop()