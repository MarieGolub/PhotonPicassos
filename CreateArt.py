import matplotlib.pyplot as plt
import pandas as pd
from pandas import DataFrame

data = pd.read_csv("ExampleData.csv")

print(data)

X = DataFrame(data, columns = ["X"])
y = DataFrame(data, columns = ["Y"])

colours = []
sizes = []
opacities  = []

plt.figure(figsize=(10,6))
plt.scatter(X, y, alpha = 0.3)

plt.title('Simulation Data')
plt.xlabel('X position')
plt.ylabel('Y position')

plt.show()