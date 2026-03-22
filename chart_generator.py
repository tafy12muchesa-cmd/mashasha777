import matplotlib.pyplot as plt

class ChartGenerator:
    def __init__(self, data):
        self.data = data

    def plot(self):
        plt.plot(self.data)
        plt.show()
