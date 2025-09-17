import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# load the data
df=pd.read_csv('mtcars.csv')

# check the data
# print(df.head(5))

# print(df.shape)

plt.scatter(df['wt'],df['qsec'],
            marker='*',label='graph1',color='red')

plt.xlabel('wt')
plt.ylabel('qsec')
plt.legend()
plt.title('Cars')
plt.grid()
plt.show()


