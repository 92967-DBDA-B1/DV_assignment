import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# load the data
df=pd.read_csv('mtcars.csv')



# plot the chart
plt.plot(df['wt'],df['qsec'],
            linestyle='-.',label='graph1',color='yellow')


# configure the labels
plt.title('Cars')
plt.xlabel('wt')
plt.ylabel('qsec')
plt.legend()
plt.grid()

# show the chart
plt.show()


