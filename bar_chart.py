print("Anas Shahzad")
print("Date 29/05/2026\n")

print("Matplotlib Bar Chart") 

import matplotlib.pyplot as plt

subjects = ["AI", "SE", "DB", "Web"]
marks = [95, 90, 85, 88]

plt.bar(subjects, marks)

plt.title("Student Marks")
plt.xlabel("Subjects")
plt.ylabel("Marks")

plt.show()

