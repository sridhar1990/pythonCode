import pandas as pd

import matplotlib.pyplot as plt

x = [10,20,30,40,50]

y = [1000,2000,3000,4000,5000]

plt.scatter(x=x,y=y,s=50,linewidth=20,marker='*',edgecolor='blue',color='red')

plt.title('Test')

plt.xlabel('Xaxis')

plt.ylabel('Yaxis')

plt.show()
