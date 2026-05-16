import matplotlib.pyplot as plt

students_names=["Muhammad", "Priya", "Sumaiya", "Ayan", "Ahnaf", "Isaac", "Shimanto", "Lamia"]
students_marks=[39, 40, 42, 21, 50, 34, 45, 46]
marks_perc = []
for x in students_marks:
    res = (x/50)*100
    marks_perc.append(res)
print(marks_perc)

def marks_line_chart():
    plt.plot(students_names,students_marks)
    plt.title("Students Marks Graph")
    plt.xlabel("Students Names")
    plt.ylabel("Students Mark")
    plt.show()

marks_line_chart()

def percentage_bar_chart():
    plt.bar(students_names,marks_perc)
    plt.title("Students Percentage Graph")
    plt.xlabel("Student Names")
    plt.ylabel("Student Percentage")
    plt.show()
percentage_bar_chart()

    