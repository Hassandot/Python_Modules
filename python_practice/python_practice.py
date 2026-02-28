
from matplotlib.patches import bbox_artist
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
'''
The number of visualization we can do with the help of matplotlib are as follows
**Line graph:** Trends over time.  
**Bar graph:** Compare categories.  
**Pie graph:** Parts of a whole.  
**Histogram:** Distribution of numerical data.  
**Scatter plot:** Relationship between two variables.


#some points to consider
**Data point:** A single value on a plot represented by a marker.
**Axis:** One reference line (e.g., x or y) for plotting data scales.
**Axes:** The plural of axis, referring to both the x and y lines together.
**Figure:** The entire window or page that contains the plot(s).
**Plot:** The chart/graph itself, residing within a figure.
**Marker:** The symbol (circle, cross, etc.) used to plot a data point.
**Line style:** The appearance of a line (solid, dashed, dotted).
**Color:** The hue used to distinguish different data sets.
**Legend:** The key that identifies what each color/marker represents.
**Label:** The descriptive text on an axis explaining the data.
**Title:** The heading that describes the entire plot.
'''
#ploting basic

# x=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
# y=[10000,15000,30000,50000,100000,12000,34000]
# plt.plot(x,y,linestyle='--',marker='o',linewidth=3,label='week sales 2025',color='red')
# plt.xlabel('DAYS OF THE WEEK')
# plt.ylabel('SALES OF THE WEEK')
# plt.legend(loc='upper left',fontsize=12)
# plt.title('HASSAN BUISNESS REVENUE',loc='center',color='blue')
# plt.grid(linestyle=':',color='gray',linewidth=2)
# plt.ylim(0,150000)
# plt.show()
#plt.yticks([100000],['MAX SALE'])


#ADVANCED PLOTTING 
'''
# Your data
x = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
y = [10000, 15000, 30000, 50000, 100000, 12000, 34000]

# Create figure and axes with custom size and DPI
fig, ax = plt.subplots(figsize=(12, 7), dpi=100)

# Advanced plotting with more styling options
ax.plot(x, y, 
        linestyle='--', 
        marker='o', 
        markersize=10,
        markerfacecolor='gold',
        markeredgecolor='red',
        markeredgewidth=2,
        linewidth=3, 
        label='Week Sales 2025', 
        color='red',
        alpha=0.8)  # Transparency

# Enhanced labels with custom fonts
ax.set_xlabel('DAYS OF THE WEEK', fontsize=14, fontweight='bold', labelpad=15)
ax.set_ylabel('SALES OF THE WEEK', fontsize=14, fontweight='bold', labelpad=15)

# Advanced title styling
ax.set_title('HASSAN BUSINESS REVENUE', 
             loc='center', 
             color='blue', 
             fontsize=16, 
             fontweight='bold',
             pad=20)

# Customize ticks
ax.tick_params(axis='x', rotation=45, labelsize=11)
ax.tick_params(axis='y', labelsize=11)

# Enhanced grid
ax.grid(True, linestyle=':', color='gray', linewidth=1, alpha=0.7)

# Set limits and add some padding
ax.set_ylim(0, 150000)
ax.set_xlim(-0.5, len(x)-0.5)  # Add padding on x-axis

# Advanced legend
ax.legend(loc='upper left', fontsize=12, framealpha=0.9, shadow=True)

# Add some annotations for the peak value
max_idx = y.index(max(y))
ax.annotate(f'Peak: ${y[max_idx]:,}', 
            xy=(max_idx, y[max_idx]), 
            xytext=(max_idx, y[max_idx] + 15000),
            arrowprops=dict(arrowstyle='->', color='darkred', lw=1.5),
            ha='center',
            fontweight='bold')

# Customize the spine (border) visibility
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_alpha(0.3)
ax.spines['bottom'].set_alpha(0.3)

# Format y-axis labels with dollar sign and commas
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x:,.0f}'))

# Add a subtle background color
ax.set_facecolor('#f8f9fa')
fig.patch.set_facecolor('white')

# Adjust layout to prevent label cutting
plt.tight_layout()

plt.show()

'''

#bar charts 

#x=['Hassan Tanveer','Cardinal','Kawa(Umair)','Batakh(Haziq)','Khokar(Ehsan)' ]
#y=[50,15,15,15,5]
# plt.barh(x,y,label='Stokes Share',color='red')
# plt.title('VISION_CODE ENTERPRISES')
# plt.xlabel('Partners')
# plt.ylabel('Share in Stocks')
# plt.legend(fontsize=12)
# plt.show()

#pie chart
#plt.pie(y,labels=x,autopct='%1.1f%%',colors=['green','red','lightblue','gray','yellow'])
#plt.title('VISION_CODE ENTERPRISES')
#plt.show()


#histogram continues data
# scores=[99,89,32,45,67,78,12,45,67,44,77,2,22,55,100,45,78,34,33,32]
# plt.hist(scores,bins=10,color='yellow',edgecolor='red')
# plt.xlabel('Scores Range')
# plt.ylabel('Number of students')
# plt.show()

#scatter plot relation between two varaibles 

# sales=[1000,1300,1400,1500,2000]
# ads=[10,20,40,50,60]
# sales1=[1300,1600,1800,1900,2400]
# plt.scatter(ads,sales,color='red',marker='^',label='COCK ads sales relation')
# plt.scatter(ads,sales1,color='darkblue',marker='o',label='NEXT COLA ads sales relation')
# plt.legend()
# plt.xlabel('ADS')
# plt.ylabel('SALES')
# plt.grid(True)
# plt.title("Comparison between two companies")
# plt.show()

#sub plotting

fig,ax=plt.subplots(2,3,figsize=(10,7))
x=[2,3,4,5,6,7,8,9,10]
y=[10,20,34,32,21,21,45,55,66]
ax[0,0].plot(x,y)
ax[0,0].set_title('Line Graph')
ax[0,1].bar(x,y)
ax[0,1].set_title('Bar Chart')
partners=['hassan','mujaddad','haziq','umair','ehsan']
shares=[50,15,15,15,5]
ax[1,0].pie(shares,labels=partners,autopct='%1.1f%%',colors=['red','yellow','gray','lightblue','green'])
ax[1,0].set_title('Shares distribution')
ax[1,1].scatter(x,y,marker='o',color='red')
ax[1,1].set_title('Scatter Plot of Points')
ax[0,2].hist(y,bins=3,color='yellow',edgecolor='red')
ax[0,2].set_title('Histogram')
ax[1,2].barh(x,y,color='orange')
ax[1,2].set_title('Bar Chart')
fig.suptitle('<<<<<-----The comparison of different charts----->>>>>')
fig.set_facecolor('red')
plt.tight_layout()
plt.savefig('Diagrams.png',dpi=100,bbox_inches='tight')
plt.show()