# 🎮 Tic Tac Toe Collection

The classic Tic Tac Toe game implemented in two different Python GUI frameworks - Kivy and Tkinter - demonstrating how the same game logic can be built with different tools and design philosophies.

## 🎯 Framework Comparison

| Feature | Kivy Version | Tkinter Version |
|---------|--------------|-----------------|
| **GUI Framework** | KivyMD (Material Design) | Tkinter (Standard) |
| **Platform** | Mobile & Desktop | Desktop |
| **UI Style** | Modern Material Design | Classic Desktop |
| **Score Tracking** | ✅ Persistent score | ❌ Single game |
| **Visual Feedback** | ✅ Winning line highlight | ✅ Winning line highlight |
| **Theme** | Dark theme with lime accent | Brown/orange theme |

## 🚀 Installation & Usage

### Kivy Version
```bash
pip install kivymd
python kivy_version/kivy_version.py
```

Tkinter Version

```bash
# Tkinter is built into Python
python tkinter_version/tkinter_version.py
```

✨ Features Common to Both

· 3x3 Game Grid - Classic Tic Tac Toe board
· Turn-based Gameplay - X and O alternate turns
· Win Detection - All 8 winning combinations
· Tie Detection - Full board without winner
· Visual Feedback - Highlighted winning lines
· Restart Functionality - Play multiple games

🎨 Unique Features

Kivy Version

· Score Tracking - Persistent X and O win counts
· Random First Turn - Random player starts each game
· Material Design - Modern, mobile-friendly interface
· Dark Theme - Easy on the eyes

Tkinter Version

· Classic Desktop Feel - Familiar windowed application
· Simple Grid Layout - Clean 3x3 button arrangement
· Color-coded Feedback - Visual win/tie indicators

💡 Technical Implementation

Game Logic (Both Versions)

· 8 Win Conditions - 3 rows, 3 columns, 2 diagonals
· Turn Management - Alternating X and O placement
· Board State Tracking - 3x3 grid representation

🎮 Gameplay Features

· Smart Turn Management - Prevents overwriting moves
· Instant Win Detection - Highlights winning combination
· Tie Game Handling - Visual indication of drawn games
· Quick Restart - Reset board for continuous play

🌟 Learning Outcomes

This collection demonstrates:

· Same game logic, different frameworks
· Mobile vs Desktop UI considerations
· Event handling variations
· Component-based vs traditional GUI programming
· Material Design vs classic desktop aesthetics

🤝 Contributing

Feel free to:

· Add AI opponents
· Implement network multiplayer
· Create additional GUI versions (PyQt, etc.)
· Enhance UI/UX features

From classic desktop to modern mobile - Exploring different ways to build the same timeless game! 🎯