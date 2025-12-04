class Reminder:
    def __init__(self, name, minutes):
        self.name = name
        self.duration = minutes * 60
        self.remaining = self.duration
        self.running = False
        self.paused = False

    def start(self):
        self.running = True
        self.paused = False

    def pause(self):
        self.paused = True

    def resume(self):
        if self.running:
            self.paused = False

    def stop(self):
        self.running = False
        self.paused = False
        self.remaining = self.duration

    def tick(self):
        if not self.running or self.paused:
            return False

        if self.remaining > 0:
            self.remaining -= 1
            return False  # belum selesai

        # Selesai
        self.running = False
        return True
