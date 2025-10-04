import tkinter as tk
from tkinter import messagebox, ttk
import random
import webbrowser

# Mood to playlist mapping
mood_playlists = {
    "Happy": [
        {"title": "Sunshine Vibes", "url": "https://open.spotify.com/playlist/1SZWPl0E3Hc6TcJQJldod2?si=b5df16c2aa5243e2"},
        {"title": "Good Vibes Only", "url": "https://open.spotify.com/playlist/1lxsAI0VWieqR1ganIMfMN?si=b9b6f7eedbd04a4a"}
    ],
    "Sad": [
        {"title": "Hearstrings", "url":"https://open.spotify.com/playlist/3YE9ZXQNHLV6P8daFsLj6u?si=d2e4b9f022974fd7"},
        {"title": "Rainy Day Soul", "url": "https://open.spotify.com/playlist/0LNaTTSrnKF0uOiRsCMwDP?si=5583e89f8d0e466a"}
    ],
    "Energetic": [
        {"title": "Power Up", "url": "https://open.spotify.com/playlist/3h0wVXFIzVD7j7JjyZtUK2?si=52f996ed902446fe"},
        {"title": "Adrenaline Rush", "url": "https://open.spotify.com/playlist/4G0FSjWuDArL8Rcm82Elxs?si=b334f6a3a33c4cba"}
    ],
    "Chill": [
        {"title": "Late Night Feels", "url": "https://open.spotify.com/playlist/4ajXWE6ND6ypfgC7ccmEJk?si=b60540fa3b004ec8"},
        {"title": "Lazy Sunday Morning", "url": "https://open.spotify.com/playlist/4jfXHSmxtSMJ5ZzZmtJ19S?si=7db24f59469c430c"}
    ],
    "Angry": [
        {"title": "Rage Mode", "url": "https://open.spotify.com/playlist/39XQX8AnuxgN0rPYKVUdj2?si=044cd8d28d894843"},
        {"title": "Let It All Out", "url": "https://open.spotify.com/playlist/1lBElG0q6G4tW3tTn2tvOw?si=978e06c114a449b0"} 
    ]
}
# Mood quotes
mood_quotes = {
    "Happy": [
        "Happiness is a choice, not a result. Nothing will make you happy until you choose to be happy.",
        "The secret of being happy is accepting where you are in life and making the most out of every day."
    ],
    "Sad": [
        "Every storm runs out of rain, just like every dark night turns into day.",
        "It's okay to not be okay. This feeling is temporary."
    ],
    "Energetic": [
        "Energy and persistence conquer all things!",
        "Your energy introduces you before you even speak."
    ],
    "Chill": [
        "Sometimes the most productive thing you can do is relax.",
        "Stay calm and collected. Life is better that way."
    ],
    "Angry": [
        "Anger is a wind which blows out the lamp of the mind.",
        "Holding onto anger is like drinking poison and expecting the other person to die."
    ]
}

class MoodTunesApp:
    def __init__(self, root):
        self.root = root
        self.root.title("MoodTunes")
        self.root.geometry("500x400")
        
        # Mood history list
        self.mood_history = []
        
        # Create UI elements
        self.create_widgets()
        
    def create_widgets(self):
        # Main frame
        main_frame = tk.Frame(self.root, padx=20, pady=20)
        main_frame.pack(expand=True, fill=tk.BOTH)
        
        # Title label
        title_label = tk.Label(
            main_frame, 
            text="🎵 MoodTunes 🎵", 
            font=("Arial", 20, "bold"),
            fg="#4a6fa5"
        )
        title_label.pack(pady=10)
        
        # Mood selection label
        mood_label = tk.Label(
            main_frame, 
            text="How are you feeling today?", 
            font=("Arial", 12)
        )
        mood_label.pack(pady=5)
        
        # Mood dropdown
        self.mood_var = tk.StringVar()
        mood_dropdown = ttk.Combobox(
            main_frame,
            textvariable=self.mood_var,
            values=list(mood_playlists.keys()),
            state="readonly",
            font=("Arial", 12)
        )
        mood_dropdown.pack(pady=10, ipadx=20, ipady=5)
        mood_dropdown.current(0)  # Set default to first option
        
        # Get recommendations button
        recommend_btn = tk.Button(
            main_frame,
            text="Get Music Recommendations",
            command=self.show_recommendations,
            bg="#4a6fa5",
            fg="white",
            font=("Arial", 12),
            padx=10,
            pady=5
        )
        recommend_btn.pack(pady=10)
        
        # Recommendations frame (initially empty)
        self.recommendations_frame = tk.Frame(main_frame)
        self.recommendations_frame.pack(fill=tk.X, pady=10)
        
        # Mood history label
        history_label = tk.Label(
            main_frame, 
            text="Your Mood History:", 
            font=("Arial", 10)
        )
        history_label.pack(pady=(20, 5))
        
        # Mood history display
        self.history_text = tk.Text(
            main_frame,
            height=4,
            width=50,
            font=("Arial", 10),
            state=tk.DISABLED
        )
        self.history_text.pack()
        
    def show_recommendations(self):
        selected_mood = self.mood_var.get()
        
        # Add to mood history
        self.mood_history.append(selected_mood)
        self.update_history()
        
        # Clear previous recommendations
        for widget in self.recommendations_frame.winfo_children():
            widget.destroy()
            
        # Get random quote for the mood
        quote = random.choice(mood_quotes[selected_mood])
        
        # Display quote
        quote_label = tk.Label(
            self.recommendations_frame,
            text=f'"{quote}"',
            font=("Arial", 10, "italic"),
            wraplength=400,
            justify=tk.CENTER
        )
        quote_label.pack(pady=(0, 10))
        
        # Display playlist recommendations
        rec_label = tk.Label(
            self.recommendations_frame,
            text=f"Recommended {selected_mood} Playlists:",
            font=("Arial", 12, "bold")
        )
        rec_label.pack(pady=5)
        
        for playlist in mood_playlists[selected_mood]:
            playlist_frame = tk.Frame(self.recommendations_frame)
            playlist_frame.pack(fill=tk.X, pady=5)
            
            title_label = tk.Label(
                playlist_frame,
                text=playlist["title"],
                font=("Arial", 10),
                anchor=tk.W
            )
            title_label.pack(side=tk.LEFT, padx=5)
            
            open_btn = tk.Button(
                playlist_frame,
                text="Open",
                command=lambda url=playlist["url"]: webbrowser.open(url),
                bg="#4a6fa5",
                fg="white",
                font=("Arial", 8),
                padx=5
            )
            open_btn.pack(side=tk.RIGHT)
    
    def update_history(self):
        self.history_text.config(state=tk.NORMAL)
        self.history_text.delete(1.0, tk.END)
        
        # Show last 5 moods (most recent first)
        recent_history = self.mood_history[-5:][::-1]
        for mood in recent_history:
            self.history_text.insert(tk.END, f"- {mood}\n")
        
        self.history_text.config(state=tk.DISABLED)

# Create and run the application
if __name__ == "__main__":
    root = tk.Tk()
    app = MoodTunesApp(root)
    root.mainloop()