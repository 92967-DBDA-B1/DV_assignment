import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def function1():
    df=pd.read_csv('tips.csv')
    numeric_df = df.select_dtypes(include=['number'])
    
    # print(df.dtypes)
    
    # bill=df['total_bill']
    
    plt.style.use('ggplot')
    
    plt.boxplot(numeric_df,patch_artist=True,
                boxprops={'facecolor':'pink','alpha':0.75},
                medianprops={'color':'black','linewidth':1.2})
    
    plt.title('Boxplot of advertise',fontsize=14,fontweight=20)
    
    
    plt.show()
    
    
    
function1()