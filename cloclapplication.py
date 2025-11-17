import tkinter as tk
from tkinter import ttk, messagebox
import time

class ClockSuiteApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Clock Suite - Clock, Timer, Stopwatch, Alarm")
        self.root.geometry("500x400")
        self.root.resizable(False, False)

        notebook = ttk.Notebook(root)
        notebook.pack(expand=True, fill="both")

        # ----- Clock Tab -----
        clock_frame = ttk.Frame(notebook)
        notebook.add(clock_frame, text="Clock")

        self.clock_label = tk.Label(clock_frame, font=("Arial", 40, "bold"))
        self.clock_label.pack(expand=True)
        self.update_clock()

        # ----- Timer Tab -----
        timer_frame = ttk.Frame(notebook)
        notebook.add(timer_frame, text="Timer")

        self.timer_label = tk.Label(timer_frame, text="00:00:00", font=("Arial", 40, "bold"))
        self.timer_label.pack(pady=20)

        ttk.Label(timer_frame, text="Enter time in seconds:").pack()
        self.timer_entry = ttk.Entry(timer_frame, justify="center", font=("Arial", 14))
        self.timer_entry.pack(pady=5)

        timer_btn_frame = ttk.Frame(timer_frame)
        timer_btn_frame.pack(pady=10)

        ttk.Button(timer_btn_frame, text="Start", command=self.start_timer).grid(row=0, column=0, padx=5)
        ttk.Button(timer_btn_frame, text="Pause", command=self.pause_timer).grid(row=0, column=1, padx=5)
        ttk.Button(timer_btn_frame, text="Reset", command=self.reset_timer).grid(row=0, column=2, padx=5)

        self.timer_running = False
        self.timer_paused = False
        self.timer_time_left = 0
        self.timer_job = None

        # ----- Stopwatch Tab -----
        sw_frame = ttk.Frame(notebook)
        notebook.add(sw_frame, text="Stopwatch")

        self.sw_label = tk.Label(sw_frame, text="00:00:00", font=("Arial", 40, "bold"))
        self.sw_label.pack(pady=20)

        sw_btn_frame = ttk.Frame(sw_frame)
        sw_btn_frame.pack(pady=10)

        ttk.Button(sw_btn_frame, text="Start", command=self.start_stopwatch).grid(row=0, column=0, padx=5)
        ttk.Button(sw_btn_frame, text="Pause", command=self.pause_stopwatch).grid(row=0, column=1, padx=5)
        ttk.Button(sw_btn_frame, text="Reset", command=self.reset_stopwatch).grid(row=0, column=2, padx=5)

        self.sw_running = False
        self.sw_elapsed = 0  # seconds
        self.sw_job = None

        # ----- Alarm Tab -----
        alarm_frame = ttk.Frame(notebook)
        notebook.add(alarm_frame, text="Alarm")

        ttk.Label(alarm_frame, text="Set Alarm (24-hr format):", font=("Arial", 14)).pack(pady=10)

        time_frame = ttk.Frame(alarm_frame)
        time_frame.pack(pady=5)

        ttk.Label(time_frame, text="Hour (0-23):").grid(row=0, column=0, padx=5)
        self.alarm_hour = tk.Spinbox(time_frame, from_=0, to=23, width=5, font=("Arial", 12))
        self.alarm_hour.grid(row=0, column=1, padx=5)

        ttk.Label(time_frame, text="Minute (0-59):").grid(row=0, column=2, padx=5)
        self.alarm_minute = tk.Spinbox(time_frame, from_=0, to=59, width=5, font=("Arial", 12))
        self.alarm_minute.grid(row=0, column=3, padx=5)

        self.alarm_status_label = ttk.Label(alarm_frame, text="No alarm set.", font=("Arial", 12))
        self.alarm_status_label.pack(pady=10)

        alarm_btn_frame = ttk.Frame(alarm_frame)
        alarm_btn_frame.pack(pady=5)

        ttk.Button(alarm_btn_frame, text="Set Alarm", command=self.set_alarm).grid(row=0, column=0, padx=5)
        ttk.Button(alarm_btn_frame, text="Clear Alarm", command=self.clear_alarm).grid(row=0, column=1, padx=5)

        self.alarm_set = False
        self.alarm_time_str = ""
        self.check_alarm()

    # ----- Clock -----
    def update_clock(self):
        current_time = time.strftime("%H:%M:%S\n%d-%m-%Y")
        self.clock_label.config(text=current_time)
        self.root.after(1000, self.update_clock)

    # ----- Timer Methods -----
    def start_timer(self):
        if self.timer_running and not self.timer_paused:
            return

        if not self.timer_running:
            try:
                seconds = int(self.timer_entry.get())
                if seconds <= 0:
                    raise ValueError
                self.timer_time_left = seconds
            except ValueError:
                messagebox.showerror("Invalid Input", "Please enter a positive number of seconds.")
                return

        self.timer_running = True
        self.timer_paused = False
        self.update_timer()

    def update_timer(self):
        if not self.timer_running or self.timer_paused:
            return

        if self.timer_time_left > 0:
            mins, secs = divmod(self.timer_time_left, 60)
            hrs, mins = divmod(mins, 60)
            self.timer_label.config(text=f"{hrs:02d}:{mins:02d}:{secs:02d}")
            self.timer_time_left -= 1
            self.timer_job = self.root.after(1000, self.update_timer)
        else:
            self.timer_label.config(text="00:00:00")
            messagebox.showinfo("Timer Finished", "Time's up!")
            self.timer_running = False

    def pause_timer(self):
        if self.timer_running and not self.timer_paused:
            self.timer_paused = True
            if self.timer_job:
                self.root.after_cancel(self.timer_job)
                self.timer_job = None

    def reset_timer(self):
        self.timer_running = False
        self.timer_paused = False
        if self.timer_job:
            self.root.after_cancel(self.timer_job)
            self.timer_job = None
        self.timer_time_left = 0
        self.timer_label.config(text="00:00:00")
        self.timer_entry.delete(0, tk.END)

    # ----- Stopwatch Methods -----
    def start_stopwatch(self):
        if not self.sw_running:
            self.sw_running = True
            self.update_stopwatch()

    def update_stopwatch(self):
        if not self.sw_running:
            return

        self.sw_elapsed += 1
        mins, secs = divmod(self.sw_elapsed, 60)
        hrs, mins = divmod(mins, 60)
        self.sw_label.config(text=f"{hrs:02d}:{mins:02d}:{secs:02d}")
        self.sw_job = self.root.after(1000, self.update_stopwatch)

    def pause_stopwatch(self):
        if self.sw_running:
            self.sw_running = False
            if self.sw_job:
                self.root.after_cancel(self.sw_job)
                self.sw_job = None

    def reset_stopwatch(self):
        self.sw_running = False
        if self.sw_job:
            self.root.after_cancel(self.sw_job)
            self.sw_job = None
        self.sw_elapsed = 0
        self.sw_label.config(text="00:00:00")

    # ----- Alarm Methods -----
    def set_alarm(self):
        try:
            h = int(self.alarm_hour.get())
            m = int(self.alarm_minute.get())
            if not (0 <= h <= 23 and 0 <= m <= 59):
                raise ValueError
            self.alarm_time_str = f"{h:02d}:{m:02d}"
            self.alarm_set = True
            self.alarm_status_label.config(text=f"Alarm set for {self.alarm_time_str}")
        except ValueError:
            messagebox.showerror("Invalid Time", "Please enter a valid hour (0-23) and minute (0-59).")

    def clear_alarm(self):
        self.alarm_set = False
        self.alarm_time_str = ""
        self.alarm_status_label.config(text="No alarm set.")

    def check_alarm(self):
        if self.alarm_set:
            current_time = time.strftime("%H:%M")
            if current_time == self.alarm_time_str:
                self.alarm_set = False
                self.alarm_status_label.config(text="No alarm set.")
                messagebox.showinfo("Alarm", f"Alarm for {self.alarm_time_str} ringing!")
        self.root.after(1000, self.check_alarm)

if __name__ == "__main__":
    root = tk.Tk()
    app = ClockSuiteApp(root)
    root.mainloop()
