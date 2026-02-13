# take marks as input from user
print("Enter Marks Obtained in 4 Subjects: ")
math = int(input("Math : "))
english = int(input("English : "))
science = int(input("Science : "))
hindi = int(input("hindi : "))

#Let's calculate the percentage of marks
sum = math+english+science+hindi
print("sum of math, english, science and hindi")

percentage = (sum/400)*100

print(end="Percentage Mark = ")
print(percentage)