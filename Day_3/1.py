import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def function1():
    df=pd.read_csv('tips.csv')
    
    # print(list(df.columns))
    
    bill=df['total_bill']
    
    plt.style.use('ggplot')
    plt.xlabel('Total bill')
    plt.title('Bill histogram',fontweight='bold')
    
    plt.hist(bill,bins=30,edgecolor='black')
    
    plt.show()
    
    
    
function1()