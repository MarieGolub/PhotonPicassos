import matplotlib.pyplot as plt
import pandas as pd
from pandas import DataFrame
from random import randint, uniform

data = pd.read_csv("SimData_Tin.csv")

print(data)

X = DataFrame(data, columns = ["X"])
y = DataFrame(data, columns = ["Y"])

available = ['blue', 'red', 'purple', 'yellow', 'green']
colours = []
sizes = []
opacities  = []

for i in range(len(X)):
    colours.append(available[randint(0, len(available) - 1)])
    sizes.append(randint(10, 900))
    opacities.append(uniform(0.1,0.8))

plt.figure(figsize=(10,6))
plt.scatter(X, y, s = sizes, c = colours, alpha = opacities)

plt.title('Simulation Data - Tin')
plt.xlabel('X position')
plt.ylabel('Y position')

plt.show()