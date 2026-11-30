import numpy as np
import matplotlib.pyplot as plt

x = np.array(["c1","c2","c3","c4", "c5"])
y = np.array([80, 100, 62, 76, 92])

plt.xlabel("Cources")
plt.ylabel("Grades")
plt.plot(x,y)
plt.show()

plt.scatter(x,y)
plt.show()

mylabels = ["Bible", "OOP", "Calculus", "Gateway", "Old Testament"]
plt.pie(y, labels=mylabels)
plt.show()


x = np.array([2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026,])
y = np.array([12154, 11664, 12309, 10433, 12336, 14552, 15506, 15093, 15400, 15700])
plt.scatter(x,y)
plt.show()