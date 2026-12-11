print("------------------STUDENT REPORT CARD----------------------")
print("___________________________________________________________")
print("                                                           ")

a = input("Enter student name : ")
b = int(input("Enter student roll no. : "))

print("__________________Subjects information______________________")
print("                                                            ")

c = int(input("Enter English marks     : "))
d = int(input("Enter Mathematics marks : "))
e = int(input("Enter Physics mark      : "))
f = int(input("Enter Urdu marks        : "))
g = int(input("Enter Ethics marks      : "))
print("                                                            ")
print("____________________Total Numbers___________________________")

total = 500
h = c + d + e + f + g
print("Student obtained the numbers are ", h)
i = h / total * 100
print("______________________Percentage____________________________")
print("The percentage of student no. is under : ")
print(i, "%")

print("______________________Final Result_________________________")
print("                                                           ")
if i >= 90:
    print("Grade A+")
    print("congratulation! The student is passed with Great percentage.")
    print("Keep it up.")
elif i >= 80:
    print("Grade A")
    print("congratulation! The student is passed.")
    print("Keep it up.")
elif i >= 70:
    print("Good marks.")
    print("You can try good other time.")
    print("Keep it up.")
elif i >= 60:
    print("You are passed.")
    print("Keep it up.")
else:
    print("The student is failed this time.")
    print("Work Hard")
    print("You can do it. \n It was not the last chance.")
    print("You can prepare again and give exam again and go to your success.")
print("                                                             ")

print("----------------------------------------------------------------------")
print("______________________________________________________________________")
print("----------------------------------------------------------------------")
