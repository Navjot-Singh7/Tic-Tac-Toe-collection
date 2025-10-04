from kivymd.app import MDApp
from kivy.lang import Builder
import random
from kivy.core.window import Window
kv = ''' 

MDFloatLayout:
	
	MDTopAppBar:
		title: "Tic - Tac - Toe"
		pos_hint: {"top": 1}
		elevation: 10
		right_action_items: [["menu"]]
		left_action_items: [["arrow-left", lambda x: app.stop()]]
	
	MDGridLayout:
		cols: 3
		size_hint: (.7 , .35)
		pos_hint: {"center_x": .5 , "top": .85}
		
		Button:
			id: btn1
			font_size: "45sp"
			text: ""
			size_hint_y: .2
			on_release: app.on_press(btn1)
		Button:
			id: btn2
			font_size: "45sp"
			text: ""
			size_hint_y: .2
			on_release: app.on_press(btn2)
		Button:
			id: btn3
			font_size: "45sp"
			text: ""
			size_hint_y: .2
			on_release: app.on_press(btn3)
		Button:
			id: btn4
			font_size: "45sp"
			text: ""
			size_hint_y: .2
			on_release: app.on_press(btn4)
		Button:
			id: btn5
			font_size: "45sp"
			text: ""
			size_hint_y: .2
			on_release: app.on_press(btn5)
		Button:
			id: btn6
			font_size: "45sp"
			text: ""
			size_hint_y: .2
			on_release: app.on_press(btn6)
		Button:
			id: btn7
			font_size: "45sp"
			text: ""
			size_hint_y: .2
			on_release: app.on_press(btn7)
		Button:
			id: btn8
			font_size: "45sp"
			text: ""
			size_hint_y: .2
			on_release: app.on_press(btn8)
		Button:
			id: btn9
			font_size: "45sp"
			text: ""
			size_hint_y: .2
			on_release: app.on_press(btn9)
		
	MDLabel:
		id: score
		text: f"{app.turn} Goes first"
		font_size: "30sp"
		pos_hint: {"center_x": .5, "center_y": .42 }
		halign: "center"
	
	MDFillRoundFlatButton:
		text: "Play Again"
		font_size: "30sp"
		pos_hint: {"center_x": .5 , "center_y": .30}
		on_release: app.play_again()
	
	MDLabel:
		id: point
		text: f"X Wins: 0 | O Wins: 0"
		font_size: "20sp"
		pos_hint: {"center_x": .5 , "center_y": .2}
		halign: "center"
	
	MDLabel:
		text: "Made by Navjot"
		font_size: "10sp"
		pos_hint: {"center_x": .88 , "center_y": .04}
		background_color: "red"
		halign: "center"

'''

class MyGame(MDApp):
	
	player = ["X", "O"]
	turn = random.choice(player)
	press = 0
	xscore = 0
	oscore = 0
	
	def build(self):
		self.theme_cls.primary_palette = "Lime"
		self.theme_cls.theme_style = "Dark"
		Window.size = (400, 600)
		return Builder.load_string(kv)
		
	def on_press(self , btn):
		
		if self.turn == "X":
			btn.text = "X"
			btn.disabled = True
			self.root.ids.score.text = "O turn"
			self.turn = "O"
			self.check_winner()
			self.press += 1
			self.tie()
		
		elif self.turn == "O":
			btn.text = "O"
			btn.disabled = True
			self.root.ids.score.text = "X turn"
			self.turn = "X"
			self.check_winner()
			self.press += 1
			self.tie()
	
	def track_score(self):
		if self.xscore  > 0:
			self.root.ids.point.text = f"X Wins: {self.xscore} | O Wins: {self.oscore}"
		
		elif self.oscore > 0:
			self.root.ids.point.text = f"X Wins: {self.xscore} | O Wins: {self.oscore}"


	def check_winner(self):
		btn1 = self.root.ids.btn1.text
		btn2 = self.root.ids.btn2.text
		btn3 = self.root.ids.btn3.text
		btn4 = self.root.ids.btn4.text
		btn5 = self.root.ids.btn5.text
		btn6 = self.root.ids.btn6.text
		btn7 = self.root.ids.btn7.text
		btn8 = self.root.ids.btn8.text
		btn9 = self.root.ids.btn9.text
		
		if btn1 == "X" and btn2 == "X" and btn3 == "X":
			self.root.ids.score.text = "X Wins"
			self.root.ids.score.color = "lime"
			self.disable_all_btns()
			self.root.ids.btn1.background_color = "lime"
			self.root.ids.btn2.background_color = "lime"
			self.root.ids.btn3.background_color = "lime"
			self.xscore += 1
			self.track_score()
			return True
		elif btn4 == "X" and btn5 == "X" and btn6 == "X":
			self.root.ids.btn4.background_color = "lime"
			self.root.ids.score.color = "lime"
			self.root.ids.btn5.background_color = "lime"
			self.root.ids.btn6.background_color = "lime"
			self.root.ids.score.text = "X Wins"
			self.disable_all_btns()
			self.xscore += 1
			self.track_score()
			return True
		elif btn7 == "X" and btn8 == "X" and btn9 == "X":
			self.root.ids.btn7.background_color = "lime"
			self.root.ids.score.color = "lime"
			self.root.ids.btn8.background_color = "lime"
			self.root.ids.btn9.background_color = "lime"
			self.root.ids.score.text = "X Wins"
			self.disable_all_btns()
			self.xscore += 1
			self.track_score()
			return True
		elif btn1 == "X" and btn4 == "X" and btn7 == "X":
			self.root.ids.btn1.background_color = "lime"
			self.root.ids.score.color = "lime"
			self.root.ids.btn4.background_color = "lime"
			self.root.ids.btn7.background_color = "lime"
			self.root.ids.score.text = "X Wins"
			self.disable_all_btns()
			self.xscore += 1
			self.track_score()
			return True
		elif btn2 == "X" and btn5 == "X" and btn8 == "X":
			self.root.ids.btn5.background_color = "lime"
			self.root.ids.score.color = "lime"
			self.root.ids.btn2.background_color = "lime"
			self.root.ids.btn8.background_color = "lime"
			self.root.ids.score.text = "X Wins"
			self.disable_all_btns()
			self.xscore += 1
			self.track_score()
			return True
		elif btn3 == "X" and btn6 == "X" and btn9 == "X":
			self.root.ids.btn6.background_color = "lime"
			self.root.ids.score.color = "lime"
			self.root.ids.btn9.background_color = "lime"
			self.root.ids.btn3.background_color = "lime"
			self.root.ids.score.text = "X Wins"
			self.disable_all_btns()
			self.xscore += 1
			self.track_score()
			return True
		elif btn1 == "X" and btn5 == "X" and btn9 == "X":
			self.root.ids.btn1.background_color = "lime"
			self.root.ids.score.color = "lime"
			self.root.ids.btn5.background_color = "lime"
			self.root.ids.btn9.background_color = "lime"
			self.root.ids.score.text = "X Wins"
			self.disable_all_btns()
			self.xscore += 1
			self.track_score()
			return True
		elif btn3 == "X" and btn5 == "X" and btn7 == "X":
			self.root.ids.btn7.background_color = "lime"
			self.root.ids.score.color = "lime"
			self.root.ids.btn5.background_color = "lime"
			self.root.ids.btn3.background_color = "lime"
			self.root.ids.score.text = "X Wins"
			self.disable_all_btns()
			self.xscore += 1
			self.track_score()
			return True
		elif btn1 == "O" and btn2 == "O" and btn3 == "O":
			self.root.ids.btn1.background_color = "lime"
			self.root.ids.score.color = "lime"
			self.root.ids.btn2.background_color = "lime"
			self.root.ids.btn3.background_color = "lime"
			self.root.ids.score.text = "O Wins"
			self.disable_all_btns()
			self.oscore += 1
			self.track_score()
			return True
		elif btn4 == "O" and btn5 == "O" and btn6 == "O":
			self.root.ids.btn4.background_color = "lime"
			self.root.ids.score.color = "lime"
			self.root.ids.btn5.background_color = "lime"
			self.root.ids.btn6.background_color = "lime"
			self.root.ids.score.text = "O Wins"
			self.disable_all_btns()
			self.oscore += 1
			self.track_score()
			return True
		elif btn7 == "O" and btn8 == "O" and btn9 == "O":
			self.root.ids.btn7.background_color = "lime"
			self.root.ids.score.color = "lime"
			self.root.ids.btn8.background_color = "lime"
			self.root.ids.btn9.background_color = "lime"
			self.root.ids.score.text = "O Wins"
			self.disable_all_btns()
			self.oscore += 1
			self.track_score()
			return True
		elif btn1 == "O" and btn4 == "O" and btn7 == "O":
			self.root.ids.btn1.background_color = "lime"
			self.root.ids.score.color = "lime"
			self.root.ids.btn4.background_color = "lime"
			self.root.ids.btn7.background_color = "lime"
			self.root.ids.score.text = "O Wins"
			self.disable_all_btns()
			self.oscore += 1
			self.track_score()
			return True
		elif btn2 == "O" and btn5 == "O" and btn8 == "O":
			self.root.ids.btn5.background_color = "lime"
			self.root.ids.score.color = "lime"
			self.root.ids.btn2.background_color = "lime"
			self.root.ids.btn8.background_color = "lime"
			self.root.ids.score.text = "O Wins"
			self.disable_all_btns()
			self.oscore += 1
			self.track_score()
			return True
		elif btn3 == "O" and btn6 == "O" and btn9 == "O":
			self.root.ids.btn6.background_color = "lime"
			self.root.ids.score.color = "lime"
			self.root.ids.btn9.background_color = "lime"
			self.root.ids.btn3.background_color = "lime"
			self.root.ids.score.text = "O Wins"
			self.disable_all_btns()
			self.oscore += 1
			self.track_score()
			return True
		elif btn1 == "O" and btn5 == "O" and btn9 == "O":
			self.root.ids.btn1.background_color = "lime"
			self.root.ids.score.color = "lime"
			self.root.ids.btn5.background_color = "lime"
			self.root.ids.btn9.background_color = "lime"
			self.root.ids.score.text = "O Wins"
			self.disable_all_btns()
			self.oscore += 1
			self.track_score()
			return True
		elif btn3 == "O" and btn5 == "O" and btn7 == "O":
			self.root.ids.btn7.background_color = "lime"
			self.root.ids.score.color = "lime"
			self.root.ids.btn5.background_color = "lime"
			self.root.ids.btn3.background_color = "lime"
			self.root.ids.score.text = "O Wins"
			self.disable_all_btns()
			self.oscore += 1
			self.track_score()
			return True

	def play_again(self):
		self.press = 0
		self.root.ids.score.text = f"{self.turn} Goes first"
		self.root.ids.btn1.text = ""
		self.root.ids.btn1.disabled = False
		self.root.ids.btn1.background_color = 1,1,1,.95
		self.root.ids.btn2.text = ""
		self.root.ids.btn2.disabled = False
		self.root.ids.btn2.background_color = 1,1,1,.95
		self.root.ids.btn3.text = ""
		self.root.ids.btn3.disabled = False
		self.root.ids.btn3.background_color = 1,1,1,.95
		self.root.ids.btn4.text = ""
		self.root.ids.btn4.disabled = False
		self.root.ids.btn4.background_color = 1,1,1,.95
		self.root.ids.btn5.text = ""
		self.root.ids.btn5.disabled = False
		self.root.ids.btn5.background_color = 1,1,1,.95
		self.root.ids.btn6.text = ""
		self.root.ids.btn6.disabled = False
		self.root.ids.btn6.background_color = 1,1,1,.95
		self.root.ids.btn7.text = ""
		self.root.ids.btn7.disabled = False
		self.root.ids.btn7.background_color = 1,1,1,.95
		self.root.ids.btn8.text = ""
		self.root.ids.btn8.disabled = False
		self.root.ids.btn8.background_color = 1,1,1,.95
		self.root.ids.btn9.text = ""
		self.root.ids.btn9.disabled = False
		self.root.ids.btn9.background_color = 1,1,1,.95
		self.root.ids.score.color = 1,1,1,1
	
	def disable_all_btns(self):
		self.root.ids.btn1.disabled = True
		self.root.ids.btn2.disabled = True
		self.root.ids.btn3.disabled = True
		self.root.ids.btn4.disabled = True
		self.root.ids.btn5.disabled = True
		self.root.ids.btn6.disabled = True
		self.root.ids.btn7.disabled = True
		self.root.ids.btn8.disabled = True
		self.root.ids.btn9.disabled = True
	
	def tie(self):
		btn1 = self.root.ids.btn1.text
		btn2 = self.root.ids.btn2.text
		btn3 = self.root.ids.btn3.text
		btn4 = self.root.ids.btn4.text
		btn5 = self.root.ids.btn5.text
		btn6 = self.root.ids.btn6.text
		btn7 = self.root.ids.btn7.text
		btn8 = self.root.ids.btn8.text
		btn9 = self.root.ids.btn9.text
		
		if self.press == 9 and self.check_winner() != True:		
			self.root.ids.btn1.background_color = (1,0,0,1)
			self.root.ids.btn2.background_color = (1,0,0,1)
			self.root.ids.btn3.background_color = (1,0,0,1)
			self.root.ids.btn4.background_color = (1,0,0,1)
			self.root.ids.btn5.background_color = (1,0,0,1)
			self.root.ids.btn6.background_color = (1,0,0,1)
			self.root.ids.btn7.background_color = (1,0,0,1)
			self.root.ids.btn8.background_color = (1,0,0,1)
			self.root.ids.btn9.background_color = (1,0,0,1)
			self.root.ids.score.text = "Tie !!"
			self.root.ids.score.color = 1,0,0,1

MyGame().run()