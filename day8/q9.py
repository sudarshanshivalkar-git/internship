class Counter:
    def __init__(self):
        self.value = 0

    def increment(self):
        self.value += 1

    def decrement(self):
        self.value -= 1

    def display(self):
        print("Counter Value:", self.value)

c1 = Counter()

c1.display()

c1.increment()
c1.increment()
c1.display()

c1.decrement()
c1.display()