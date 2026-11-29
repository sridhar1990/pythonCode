import matplotlib.pyplot as plt

# Sample data: student exam scores
scores = [45, 52, 55, 58, 60, 61, 63, 65, 66, 68,
          70, 71, 72, 73, 75, 76, 78, 80, 82, 85,
          88, 90, 92, 95]

plt.hist(scores, bins=6, color="skyblue", edgecolor="black")
plt.title("Exam Scores")
plt.xlabel("Score")
plt.ylabel("Number of Students")

plt.savefig("histogram.png")
plt.show()
