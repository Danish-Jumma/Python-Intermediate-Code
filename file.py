# import csv
# import json
# # Writing to a csv file
# student_list = [
#     {
#         "Name" : "Alexander Mathew",
#         "age" : "22 years",
#         "subjects" : ["Mathematics", "Physics", "Computer"],
#         "is_graduated" : False 
#     },
#     {
#         "Name" : "Alexander Mathew",
#         "age" : "22 years",
#         "subjects" : ["Mathematics", "Physics", "Computer"],
#         "is_graduated" : False 
#     },
#     {
#         "Name" : "Alexander Mathew",
#         "age" : "22 years",
#         "subjects" : ["Mathematics", "Physics", "Computer"],
#         "is_graduated" : False 
#     }
# ]
# with open ("students.csv", "w", newline= "") as file:
#     writer = csv.writer(file)
#     # writer.writerow(["Name", "Age", "Grade"])
#     # writer.writerow(["Danish", "20 years", "A"])
#     # writer.writerow(["Muhammad Mir", "25 years", "A"])
#     # writer.writerow(["Jagdesh", "22 years", "A"])
#     writer.writerow(student_list)
    

# # Reading from a csv file 
# with open("students.csv", "r") as file:
#     reader = csv.reader(file)
#     for row in reader:
#         print(row)

# # python dictionary
# students = {
#     "Name" : "Alexander Mathew",
#     "age" : "22 years",
#     "subjects" : ["Mathematics", "Physics", "Computer"],
#     "is_graduated" : False 
# }


# # -------- Writing from a json file
# with open("student.json", "w") as file:
#     json.dump(students, file, indent=4)

# # -------- Reading from JSON file
# with open("student.json", "r") as file:
#     # data = json.load(file)

#     # print(data)
#     # print(f"Name: {data["Name"]}")

# ---------- Exception handling
# Exceptions are runtime errors that stop the normal flow of program.

# print(10/0)
# num = int("abc")

# ---- Use of Exception handling

# To prevent the program from stop unexpectedly and instead handle error gracefully

# ----------> Try-Expect Block

# try:
    # code that might cause an error
# except:
    # code that handle the error

try:
    num = int(input("Enter a number : "))
    print(10/num)

except:
    print("Something went wrong")