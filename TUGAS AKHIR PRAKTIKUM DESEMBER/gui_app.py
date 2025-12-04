import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from queue_manager import QueueManager
from reminder_manager import Reminder
import threading
from playsound import playsound


class ScreenTimeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Screen Time Reminder")
        self.root.geometry("600x750")

        # ---------------- BACKGROUND PIKACHU ----------------
        bg = Image.open("pikachu.jpg").resize((600, 750), Image.LANCZOS)
        self.bg_img = ImageTk.PhotoImage(bg)

        self.bg_label = tk.Label(self.root, image=self.bg_img)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        # ---------------- QUEUE SYSTEM ----------------
        self.queue = QueueManager()
        self.current_timer = None

        # ---------------- TITLE ----------------
        self.title = tk.Label(
            self.root,
            text="Limit Screen Time Reminder",
            font=("Arial", 28, "bold"),
            fg="black",
            bg="yellow"
        )
        self.title.pack(pady=10)

        # ---------------- CANVAS CIRCLE TIMER ----------------
        self.canvas = tk.Canvas(self.root, width=300, height=300, bg=self.root.cget("bg"), highlightthickness=0)
        self.canvas.pack()
        self.canvas.create_oval(10, 10, 290, 290, outline="black", width=5)
        self.timer_text = self.canvas.create_text(150, 150, text="00:00",
                                                  font=("Arial", 35, "bold"), fill="black")

        # ---------------- BUTTONS ----------------
        btn_frame = tk.Frame(self.root, bg=self.root.cget("bg"), highlightbackground="white")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Start", width=8, command=self.start_next).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Pause", width=8, command=self.pause_timer).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Resume", width=8, command=self.resume_timer).grid(row=0, column=2, padx=5)
        tk.Button(btn_frame, text="Stop", width=8, command=self.stop_timer).grid(row=0, column=3, padx=5)

        # ---------------- INPUTS ----------------
        input_frame = tk.Frame(self.root, bg=self.root.cget("bg"))
        input_frame.pack(pady=10)

        tk.Label(input_frame, text="Name:", bg=self.root.cget("bg"), fg="black").grid(row=0, column=0)
        self.entry_name = tk.Entry(input_frame)
        self.entry_name.grid(row=0, column=1, padx=5)

        tk.Label(input_frame, text="Minutes:", bg=self.root.cget("bg"), fg="black").grid(row=0, column=2)
        self.entry_min = tk.Entry(input_frame, width=6)
        self.entry_min.grid(row=0, column=3, padx=5)

        tk.Button(input_frame, text="Add", width=8, command=self.add_timer).grid(row=0, column=4, padx=5)

        # ---------------- QUEUE LIST ----------------
        tk.Label(self.root, text="Queue Timers", font=("Arial", 18, "bold"), bg=self.root.cget("bg"), fg="black").pack()
        self.queue_list = tk.Listbox(self.root, width=50, height=8)
        self.queue_list.pack()

        tk.Button(self.root, text="Delete Selected", width=20,
                  command=self.delete_selected).pack(pady=5)

        # ---------------- MAIN LOOP ----------------
        self.root.after(1000, self.timer_loop)

    # ============================================================
    # QUEUE FUNCTIONS
    # ============================================================

    def add_timer(self):
        name = self.entry_name.get().strip()
        mins = self.entry_min.get().strip()

        if not name or not mins.isdigit():
            messagebox.showerror("Error", "Invalid name or minutes.")
            return

        reminder = Reminder(name, int(mins))
        self.queue.add(reminder)
        self.refresh_queue()

        self.entry_name.delete(0, tk.END)
        self.entry_min.delete(0, tk.END)

    def delete_selected(self):
        sel = self.queue_list.curselection()
        if not sel:
            return
        self.queue.delete(sel[0])
        self.refresh_queue()

    def refresh_queue(self):
        self.queue_list.delete(0, tk.END)
        for r in self.queue.get_queue():
            self.queue_list.insert(tk.END, f"{r.name} - {r.duration//60} min")

    # ============================================================
    # TIMER LOGIC (FULL FIXED)
    # ============================================================

    def start_next(self):
        if self.current_timer:
            return

        if not self.queue.get_queue():
            messagebox.showinfo("Info", "Queue is empty!")
            return

        self.current_timer = self.queue.pop_next()
        self.current_timer.start()
        self.refresh_queue()

    def pause_timer(self):
        if self.current_timer:
            self.current_timer.pause()

    def resume_timer(self):
        if self.current_timer:
            self.current_timer.resume()

    def stop_timer(self):
        if self.current_timer:
            self.current_timer.stop()
            self.current_timer = None
            self.canvas.itemconfig(self.timer_text, text="00:00")

    def timer_loop(self):
        if self.current_timer:
            finished = self.current_timer.tick()

            mins = self.current_timer.remaining // 60
            secs = self.current_timer.remaining % 60
            self.canvas.itemconfig(self.timer_text, text=f"{mins:02d}:{secs:02d}")

            if finished:
                threading.Thread(
                    target=lambda: playsound("boom.wav"),
                    daemon=True
                ).start()

                messagebox.showinfo("Done!", "Timer finished!")
                self.current_timer = None

        self.root.after(1000, self.timer_loop)


# END OF FILE
