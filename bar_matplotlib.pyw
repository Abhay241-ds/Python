import numpy as n
import matplotlib.pyplot as plt
a=n.arange(1,8)
c=[250,130,100,50,20,10,20]
p=[40,55,50,30,40,10,32]
f=[8,5,2,5,1,0,2]
f_n=['meat','banana','tomato','beans','spanis','coconut','watermelon']
plt.bar(a,c,color='red',width=.25,label='Calories')
plt.bar(a+.25,p,color='green',width=.25,label='Potassium')
plt.bar(a+.5,f,color='blue',width=.25,label='Fat')
plt.xticks(a+.25,f_n)
plt.legend()
plt.show()