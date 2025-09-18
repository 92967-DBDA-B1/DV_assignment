import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def function1():
    df=pd.read_csv('tips.csv')

    
    day_data=df['day'].value_counts()
    labels=day_data.index
    data=day_data.values
    
    
    plt.style.use('seaborn-v0_8-dark')

    
    plt.title('Day wise distribution',fontweight='bold',fontsize=20)
    plt.pie(data,labels=labels,autopct='%1.1f%%',shadow=True,)
    
    
    plt.show()
    
    
    
function1()