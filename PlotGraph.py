import matplotlib.pyplot as plt
import pandas as pd
from pandas import DataFrame

data = pd.read_csv("SimData_Tin.csv")

print(data)

X = DataFrame(data, columns = ["X"])
y = DataFrame(data, columns = ["Y"])

plt.figure(figsize=(10,6))
plt.scatter(X, y, alpha = 0.3)

plt.title('Simulation Data - Tin')
plt.xlabel('X position')
plt.ylabel('Y position')

plt.show()