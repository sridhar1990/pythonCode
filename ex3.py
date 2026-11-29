import matplotlib.pyplot as plt

date = ["25/12", "26/12", "27/12", "28/12", "29/12", "30/12"]

temp = [8.5,10.5,6.8,7.2,5.1,9.9]

plt.xlabel("Date")

plt.ylabel("Tempature")

plt.title("Date wise Tempature")

plt.grid(True)

plt.yticks(temp)

plt.plot(date, temp, color="r", marker="2", markersize=20, linewidth=5, linestyle="dashed", kind="line")

plt.show()
