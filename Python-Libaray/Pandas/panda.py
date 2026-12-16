import numpy as np
import matplotlib.pyplot as plt

students=np.array(["Pravin","Harsh","Om","Swaraj"])

marks=np.array([
        [78,90,78,90],
        [89,85,96,78],
        [89,87,68,79],
        [89,69,78,95]
])

subjects=["python","DSA","ADBMS","NT"]

print(marks)
print(subjects)

sub_avg=marks.mean(axis=0) # subject wisw averages

std_avg=marks.mean(axis=1) # calculate student wise average

print("Subject wisw average",sub_avg)
print("Student wise average",std_avg)


# plt.plot(
#         subjects,
#         sub_avg,
#         color="blue",
#         marker=".",
#         linestyle="-",
#         linewidth=2,
#         markersize=8
# )
# plt.title("Subject wise average")
# plt.xlabel("Subject")
# plt.ylabel("Average marks")

# plt.ylim(0,100)
# plt.grid(True)
# plt.show()


# bar chart -- student wise average

# plt.bar(
#         students,
#         std_avg,
#         color=["blue","red","green","purple"]
# )
# plt.title("Student wise Average")
# plt.xlabel("students")
# plt.ylabel("Average Marks")
# plt.ylim(0,100)
# plt.grid(axis="y")
# plt.show()

# Multiple line plots

plt.plot(subjects, marks[0], marker="o", label="Pravin")
plt.plot(subjects, marks[1], marker="s", label="Harsh")
plt.plot(subjects, marks[2], marker="d", label="Om")
plt.plot(subjects, marks[3], marker="^", label="Swaraj")

plt.title("Subject wise Performance")
plt.xlabel("Subjects")
plt.ylabel("Marks")

plt.legend()

plt.grid(True)

plt.ylim(0,100)
plt.show()