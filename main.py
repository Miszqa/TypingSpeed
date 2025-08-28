import time
import tkinter as tk

# Sample text for typing
sample_text = "Gdynia is a beautiful city on the Baltic coast, known for its modernist architecture and vibrant port."


class TypingSpeedApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Typing Speed Test")
        self.root.geometry("700x400")

        self.start_time = None
        self.end_time = None

        # Instructions
        self.label = tk.Label(root, text="Type the following text as fast as you can:", font=("Helvetica", 14))
        self.label.pack(pady=10)

        # Sample text display
        self.text_display = tk.Text(root, height=4, wrap="word", font=("Helvetica", 12), bg="#f0f0f0")
        self.text_display.insert(tk.END, sample_text)
        self.text_display.config(state="disabled")
        self.text_display.pack(pady=10)

        # Typing area
        self.typing_area = tk.Text(root, height=4, wrap="word", font=("Helvetica", 12))
        self.typing_area.pack(pady=10)
        self.typing_area.bind("<FocusIn>", self.start_timer)

        # Submit button
        self.submit_btn = tk.Button(root, text="Submit", command=self.calculate_speed)
        self.submit_btn.pack(pady=10)

        # Result label
        self.result_label = tk.Label(root, text="", font=("Helvetica", 14), fg="blue")
        self.result_label.pack(pady=10)

    def start_timer(self, event):
        if not self.start_time:
            self.start_time = time.time()

    def calculate_speed(self):
        self.end_time = time.time()
        typed_text = self.typing_area.get("1.0", tk.END).strip()
        elapsed_time = self.end_time - self.start_time

        word_count = len(typed_text.split())
        wpm = round((word_count / elapsed_time) * 60)

        # Optional: check accuracy
        accuracy = self.calculate_accuracy(typed_text)

        self.result_label.config(text=f"Your typing speed: {wpm} WPM\nAccuracy: {accuracy}%")

    def calculate_accuracy(self, typed_text):
        typed_words = typed_text.split()
        sample_words = sample_text.split()
        correct = sum(1 for tw, sw in zip(typed_words, sample_words) if tw == sw)
        accuracy = round((correct / len(sample_words)) * 100)
        return accuracy


# Run the app
root = tk.Tk()
app = TypingSpeedApp(root)
root.mainloop()
