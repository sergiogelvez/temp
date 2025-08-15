import matplotlib.pyplot as plt
import numpy as np

X1 = np.arange(0, 720, 15)
X = np.radians(X1)
Y = np.sin(X)

plt.plot(X, Y, "r-")
plt.show()