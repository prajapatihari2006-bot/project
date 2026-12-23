import matplotlib.pyplot as plt
import numpy as np

xpoints= np.array([10,20,30,40])
ypoints= np.array([10,25,56,78])

plt.title("simple plot")
plt.xlabel("height")
plt.ylabel("weight")
plt.plot(xpoints,ypoints,marker='*',label='height vs weight')
plt.grid()
plt.legend()
plt.show()
