import numpy as np
from matplotlib import pyplot as plt

#period of range of cocoa production

time = np.array([2017,2018,2019,2020,2021,2022,2023,2024])
#DATA SETS
#data of ivory coast

ivory_yield = np.array([1.35,1.45,1.55,1.80,2.00,2.20,2.10,1.80])
ivory_area_harvest = np.array([ 2150, 2200, 2250, 2280, 2300, 2350, 2400, 2450])

#data of Ghana

Ghana_yield = np.array([1.03,0.87,0.74,0.97,0.85,1.04,0.68,0.53])
Ghana_area_harvest = np.array([1280, 1350, 1400, 1420, 1450, 1470, 1500, 1550])

#creation of the four plots
Panel,axes = plt.subplots(nrows= 2,ncols=2,figsize = (14,10))


#scatter plot for ivory coast

axes[0,1].scatter(time,ivory_yield,color = 'r')
axes[0,1].set_title("scatter graph for Ivory coast's harvest.")
axes[0,1].set_ylabel("Tonnes/hectare.")
axes[0,1].set_xlabel("Years.")

#scatter plot for Ghana
axes[0,0].scatter(time,Ghana_yield,color = "b")
axes[0,0].set_title("scatter graph for Ghana's harvest.")
axes[0,0].set_ylabel("Tonnes/hectare.")
axes[0,0].set_xlabel("Years.")

#bar graph for area harvested

axes[1,0].bar(time,Ghana_area_harvest, color = 'c')
axes[1,0].set_title("Bar graph for Ghana's harvested area")
axes[1,0].set_ylabel("Hectares(x000)")
axes[1,0].set_xlabel("Years")

axes[1,1].bar(time,Ghana_area_harvest, color = 'y')
axes[1,1].set_title("Bar graph for Ivory coast's harvested area")
axes[1,1].set_ylabel("Hectares(x000)")
axes[1,1].set_xlabel("Years")

Panel.suptitle("STATISTICAL COMPARISON OF COCOA YIELD BETWEEN GHANA AND COTE D'IVORE")

plt.savefig("COCOA_STATISTICS.pdf")
plt.show()
