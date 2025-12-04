class QueueManager:
    def __init__(self):
        self.queue = []

    def add(self, reminder):
        self.queue.append(reminder)

    def delete(self, index):
        if 0 <= index < len(self.queue):
            del self.queue[index]

    def pop_next(self):
        if self.queue:
            return self.queue.pop(0)
        return None

    def get_queue(self):
        return self.queue
