import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn import linear_model
df=pd.read_csv("price.csv")
x=df.iloc[:,1]
y=df.iloc[:,2]
z=plt.plot(x,y,color='green')
plt.ylabel('PRICE')
plt.xlabel("AREA")
plt.title("PROPERTY")
plt.legend()
plt.show()