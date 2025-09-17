import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# load the data
df=pd.read_csv('mtcars.csv')



# plot the chart
plt.plot(df['hp'],df['mpg'],label='graph1',color='#ff0022')


# configure the labels
plt.title('mpg vs hp')

plt.xlabel('hp')
plt.ylabel('mpg')
plt.legend()
plt.grid()

# show the chart
plt.show()


