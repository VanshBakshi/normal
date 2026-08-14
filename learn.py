# # # # import random

# # # # light = random.choice(["Red", "Yellow", "Green"])

# # # # print("Traffic Light:", light)

# # # # if light == "Red":
# # # #     print("Stop")
# # # # elif light == "Yellow":
# # # #     print("Get Ready")
# # # # else:
# # # #     print("Go")

# # # # print("=DRINK MENU ")
# # # # print("1. Hot Drink")
# # # # print("2. Cold Drink")
# # # # print("3. Soft Drink")
# # # # print("4. Alcohol")
# # # # print("5. None of These")

# # # # drink = input("Enter your choice: ").strip().lower()

# # # # if drink == "hot drink":
# # # #     print("You selected Hot Drink.")
# # # #     print("Available: Tea")

# # # # elif drink == "cold drink":
# # # #     print("You selected Cold Drink.")
# # # #     print("Available: Cold Coffee")

# # # # elif drink == "soft drink":
# # # #     print("You selected Soft Drink.")
# # # #     print("Available: Coca-Cola")

# # # # elif drink == "alcohol":
# # # #     print("You selected Alcohol.")
# # # #     print("Available: Beer")

# # # # elif drink == "none of these":
# # # #     print("No drink selected.")

# # # # else:
# # # #     print("Invalid Choice!")
    
# # # # username = input("Enter Username: ")
# # # # password = input("Enter Password: ")

# # # # if username == "vansh" and password == "12345":
# # # #     print("✅ Login Successful!")
# # # #     print("📱 Phone Unlocked")
# # # # else:
# # # #     print("❌ Incorrect Username or Password")
# # # #     print("🔒 Phone Locked")

# # # # username = input("Enter Username: ")

# # # # if username == "vansh":
# # # #     password = input("Enter Password: ")

# # # #     if password == "12345":
# # # #         print("✅ Login Successful!")
# # # #         print("📱 Phone Unlocked")
# # # #     else:
# # # #         print("❌ Incorrect Password")
# # # #         print("🔒 Phone Locked")

# # # # else:
# # # #     print("❌ Incorrect Username")
# # # #     print("🔒 Phone Locked")
   
# # # # course = input("Enter Course: ").strip().lower()

# # # # if course == "data science" or course == "ai ml" or course == "data analytics":
# # # #     time = input("Enter Batch Time (Morning/Evening): ").strip().lower()

# # # #     if time == "morning":
# # # #         print(" Your course is:", course.title())
# # # #         print(" Your batch time is: Morning (10 AM - 1 PM)")

# # # #     elif time == "evening":
# # # #         print(" Your course is:", course.title())
# # # #         print(" Your batch time is: Evening (3 PM - 5 PM)")

# # # #     else:
# # # #         print(" Batch time not available.")

# # # # else:
# # # #     print(" Course not available.")

# # # # course = input("Select course")
# # # # if course== "data science" or course == "ai ml "or course == "data analytics ":
# # # #     batch = input("Select batch").lower()
# # # #     if batch== "morning" :
# # # #         print("Evening time is 3-5   \n   Morning time is 10-1")
# # # #     elif batch =="evening":
# # # #         print("true")
# # # #     else:
# # # #         print("Timing not available")
# # # # else:
# # # #     print("Course is not available")
  
# # # # course = input("Enter Course (Data Science / AI ML / Data Analytics): ").strip().lower()

# # # # if course == "ai ml":
# # # #     print("\nCourse Available!")
# # # #     print("Specializations:")
# # # #     print("1. AI")
# # # #     print("2. ML")
# # # #     print("3. Robotics")

# # # #     time = input("\nEnter Batch Time (Morning/Evening): ").strip().lower()

# # # #     if time == "morning":
# # # #         print("\nYour course is AI ML")
# # # #         print("Specialization: AI, ML, Robotics")
# # # #         print("Batch Time: Morning (10 AM - 1 PM)")

# # # #     elif time == "evening":
# # # #         print("\nYour course is AI ML")
# # # #         print("Specialization: AI, ML, Robotics")
# # # #         print("Batch Time: Evening (3 PM - 5 PM)")

# # # #     else:
# # # #         print("Batch not available.")

# # # # elif course == "data science":
# # # #     print("\nCourse Available!")
# # # #     print("Topics:")
# # # #     print("1. Python")
# # # #     print("2. Graph")
# # # #     print("3. Pandas")

# # # #     time = input("\nEnter Batch Time (Morning/Evening): ").strip().lower()

# # # #     if time == "morning":
# # # #         print("\nYour course is Data Science")
# # # #         print("Topics: Python, Graph, Pandas")
# # # #         print("Batch Time: Morning (10 AM - 1 PM)")

# # # #     elif time == "evening":
# # # #         print("\nYour course is Data Science")
# # # #         print("Topics: Python, Graph, Pandas")
# # # #         print("Batch Time: Evening (3 PM - 5 PM)")

# # # #     else:
# # # #         print("Batch not available.")

# # # # elif course == "data analytics":
# # # #     print("\nCourse Available!")
# # # #     print("Topics:")
# # # #     print("1. Bar Chart")
# # # #     print("2. Data Cleaning")

# # # #     time = input("\nEnter Batch Time (Morning/Evening): ").strip().lower()

# # # #     if time == "morning":
# # # #         print("\nYour course is Data Analytics")
# # # #         print("Topics: Bar Chart, Data Cleaning")
# # # #         print("Batch Time: Morning (10 AM - 1 PM)")

# # # #     elif time == "evening":
# # # #         print("\nYour course is Data Analytics")
# # # #         print("Topics: Bar Chart, Data Cleaning")
# # # #         print("Batch Time: Evening (3 PM - 5 PM)")

# # # #     else:
# # # #         print("Batch not available.")

# # # # else:
# # # #     print("Course not available.")  

# # # # movie = input("Enter Movie Name: ")

# # # # language = input("Choose Language (English/Hindi/Tamil): ").strip().lower()

# # # # if language in ["english", "hindi", "tamil"]:

# # # #     date = input("Enter Date (DD/MM/YYYY): ")
# # # #     time = input("Choose Time (10 AM / 2 PM / 6 PM): ").strip().lower()

# # # #     if time in ["10 am", "2 pm", "6 pm"]:
# # # #         print(f"\n🎬 Movie Ticket Confirmed\nMovie : {movie}\nLanguage : {language.title()}\nDate : {date}\nTime : {time.upper()}")
# # # #     else:
# # # #         print("❌ Show time not available.")

# # # # else:
# # # #     print("❌ Language not available.")

# # # # we_take = random.choice([1,2,3])
# # # # yours = int(input("enter ur num 1 to 3"))

# # # # if yours == we_take:print("u win")
# # # # else : print("looser")

# # # # ce = 0
# # # # co = 0
# # # # s = 0

# # # # n = int(input("Enter how many numbers: "))

# # # # for i in range(n):
# # # #     num = int(input("Enter a number: "))
# # # #     s = s + num

# # # #     if num % 2 == 0:
# # # #         ce = ce + 1
# # # #     else:
# # # #         co = co + 1

# # # # print("Sum =", s)
# # # # print("Count of Even Numbers =", ce)
# # # # print("Count of Odd Numbers =", co)

# # # # ce = 0
# # # # co = 0
# # # # se = 0
# # # # so = 0
# # # # s = 0

# # # # n = int(input("Enter how many numbers: "))

# # # # for i in range(n):
# # # #     num = int(input("Enter a number: "))
# # # #     s = s + num

# # # #     if num % 2 == 0:
# # # #         ce = ce + 1
# # # #         se = se + num
# # # #     else:
# # # #         co = co + 1
# # # #         so = so + num

# # # # print("Total Sum =", s)
# # # # print("Count of Even Numbers =", ce)
# # # # print("Count of Odd Numbers =", co)
# # # # print("Sum of Even Numbers =", se)
# # # # print("Sum of Odd Numbers =", so)

# # # # a = input("Enter a word: ")

# # # # rev = ""

# # # # for ch in a:
# # # #     rev = ch + rev

# # # # print("Reverse =", rev)

# # # # if a == rev:
# # # #     print("Palindrome")
# # # # else:
# # # #     print("Not Palindrome")

# # # # a = input("Enter a word: ")

# # # # e = ""

# # # # for i in a:
# # # #     e = i + e

# # # # if a == e:
# # # #     print("Palindrome")
# # # # else:
# # # #     print("Not Palindrome")

# # # # a = input("Enter a string: ").lower()

# # # # vowel = 0
# # # # consonant = 0
# # # # space = 0
# # # # word = 1

# # # # for i in a:
# # # #     if i in "aeiou":
# # # #         vowel = vowel + 1
# # # #     elif i == " ":
# # # #         space = space + 1
# # # #         word = word + 1
# # # #     elif i:
# # # #         consonant = consonant + 1

# # # # print("Vowels:", vowel)
# # # # print("Consonants:", consonant)
# # # # print("Spaces:", space)
# # # # print("Words:", word)

# # # # print("\nCharacter Index:")

# # # # for i in range(len(a)):
# # # #     print("Index", i, ":", a[i])

# # # # a = input("Enter first string: ")
# # # # b = input("Enter second string: ")

# # # # if len(a) != len(b):
# # # #     print("Not Anagram")
# # # # else:
# # # #     c = 0

# # # #     for i in a:
# # # #         if a.count(i) == b.count(i):
# # # #             c = c + 1

# # # #     if c == len(a):
# # # #         print("Anagram")
# # # #     else:
# # # #         print("Not Anagram")
    
# # # # n = 10

# # # # sum = n * (n + 1) // 2

# # # # print( sum)  
      
# # # # n = 10
# # # # sum = 0

# # # # for i in range(1, n + 1):
# # # #     sum = sum + i

# # # # print("Sum =", sum)  

# # # # a = input("Enter a sentence: ")
# # # # e = ""

# # # # for i in a + " ":
# # # #     if i != " ":
# # # #         e = e + i
# # # #     else:
# # # #         for i in range(len(e) - 1, -1, -1):
# # # #             print(e[i], end="")
# # # #         print(" ", end="")
# # # #         e = ""

# # # # a = input("Enter first string: ")
# # # # b = input("Enter second string: ")

# # # # if len(a) != len(b):
# # # #     print("Not Anagram")
# # # # else:
# # # #     c = 0

# # # #     for i in a:
# # # #         print("\nCurrent Character:", i)
# # # #         print("Count in first string :", a.count(i))
# # # #         print("Count in second string:", b.count(i))

# # # #         if a.count(i) == b.count(i):
# # # #             c = c + 1
# # # #             print("Counts are same")
# # # #         else:
# # # #             print("Counts are different")

# # # #         print("Current value of c =", c)

# # # #     print("\nFinal value of c =", c)
# # # #     print("Length of string =", len(a))

# # # #     if c == len(a):
# # # #         print("Anagram")
# # # #     else:
# # # #         print("Not Anagram")

# # # # c=0
# # # # while c<5:
# # # #     if c == 2:
# # # #         print("jj")
# # # #     if c == 3:
# # # #         pass
# # # #         print("moo")
    
# # # #     if c == 4:
# # # #         break
# # # #     c+=1
# # # #     print(c)
    
# # # # print("hh")
    
# # # # i = 1

# # # # while i <= 10:
# # # #     print(i)
# # # #     i = i + 2
    
# # # # i = 1

# # # # while i < 10:
# # # #     i = i + 1

# # # #     if i % 2 == 0:
# # # #         continue

# # # #     print(i)

# # # # num = int(input("Enter a number: "))

# # # # i = 1

# # # # while i <= 10:
# # # #     print(num, "x", i, "=", i*num)
# # # #     i += 1

# # # # a = int(input("Enter first number: "))
# # # # b = int(input("Enter second number: "))

# # # # t = a
# # # # r = 0

# # # # while t > 0:
# # # #     d = t % 10
    
# # # #     r = r * 10 + d
    
# # # #     t = t // 10
   
# # # # if r == b:
# # # #     print("Yes.")
# # # # else:
# # # #     print("No")

# # # # pin = 12345
# # # # balance = 10

# # # # p = int(input("Enter PIN: "))

# # # # if p == pin:

# # # #     while(True):

# # # #         print("\n===== ATM MENU =====")
# # # #         print("1. Balance Check")
# # # #         print("2. Withdraw")
# # # #         print("3. Deposit")
# # # #         print("4. Exit")

# # # #         ch = int(input("Enter Your Choice: "))

# # # #         if ch == 1:
# # # #             print("Current Balance =", balance)

# # # #         elif ch == 2:
# # # #             amt = int(input("Enter Withdraw Amount: "))

# # # #             if amt <= balance:
# # # #                 balance = balance - amt
# # # #                 print("Withdraw Successful")
# # # #                 print("New Balance =", balance)
# # # #             else:
# # # #                 print("Insufficient Balance")

# # # #         elif ch == 3:
# # # #             amt = int(input("Enter Deposit Amount: "))
# # # #             balance = balance + amt
# # # #             print("Deposit Successful")
# # # #             print("New Balance =", balance)

# # # #         elif ch == 4:
# # # #             print("Thank You for Using ATM")
# # # #             break

# # # #         else:
# # # #             print("Invalid Choice")

# # # # else:
# # # #     print("Wrong PIN")

# # # # import random

# # # # user = input("enter")
# # # # c = random.choice('apl', 'bana','or')

# # # # if  user == c:
# # # #     print ('win')
# # # # else:print("loser")

# # # # n = int(input("Enter number of lines: "))

# # # # for i in range(1, n + 1):
# # # #     for j in range(i):
# # # #         print("*", end="")
# # # #     print()

# # # # for i in range(1, n + 1):
# # # #     for j in range(n - i):
# # # #         print(" ", end="")
# # # #     for k in range(i):
# # # #         print("*", end="")
# # # #     print()

# # # # password = input("Enter Password: ")

# # # # capital = 0
# # # # small = 0
# # # # digit = 0
# # # # special = 0

# # # # if len(password) >= 8:

# # # #     for ch in password:
# # # #         if 'A' <= ch <= 'Z':
# # # #             capital = 1
# # # #         elif 'a' <= ch <= 'z':
# # # #             small = 1
# # # #         elif '0' <= ch <= '9':
# # # #             digit = 1
# # # #         else:
# # # #             special = 1

# # # #     if capital and small and digit and special:
# # # #         if password == "Vansh123@qq":
# # # #             print("Login Done")
# # # #         else:
# # # #             print("Incorrect Password")
# # # #     else:
# # # #         print("Weak Password")

# # # # else:
# # # #     print("Password must be at least 8 characters")

# # # # def fahre(f):
# # # #     c = (f - 32) * 5 / 9
# # # #     return c

# # # # f= float(input("Enter temperature in Fahrenheit: "))

# # # # celsius = fahre(f)

# # # # print("Temperature in Celsius =", celsius) 

# # # # def table(n):
# # # #     for i in range(1, 11):
# # # #         print(n, "x", i, "=", n * i)

# # # # num = int(input("Enter a number: "))
# # # # table(num)

# # # # import os

# # # # filename = "student.txt"

# # # # def create_file():
# # # #     with open(filename, "w") as f:
# # # #         data = input("Enter data: ")
# # # #         f.write(data)
# # # #     print("File created successfully.")

# # # # def read_file():
# # # #     try:
# # # #         with open(filename, "r") as f:
# # # #             print("\n----- File Data -----")
# # # #             print(f.read())
# # # #             print("---------------------")
# # # #     except FileNotFoundError:
# # # #         print("File does not exist.")

# # # # def update_file():
# # # #     try:
# # # #         with open(filename, "a") as f:
# # # #             data = input("Enter new data: ")
# # # #             f.write("\n" + data)
# # # #         print("Data updated successfully.")
# # # #     except FileNotFoundError:
# # # #         print("File does not exist.")

# # # # def clear_file():
# # # #     try:
# # # #         open(filename, "w").close()
# # # #         print("File data cleared.")
# # # #     except FileNotFoundError:
# # # #         print("File does not exist.")

# # # # def delete_file():
# # # #     if os.path.exists(filename):
# # # #         os.remove(filename)
# # # #         print("File deleted successfully.")
# # # #     else:
# # # #         print("File does not exist.")

# # # # while True:
# # # #     print("\n===== FILE MANAGEMENT =====")
# # # #     print("1. Create File")
# # # #     print("2. Read File")
# # # #     print("3. Update File")
# # # #     print("4. Clear File")
# # # #     print("5. Delete File")
# # # #     print("6. Exit")

# # # #     choice = input("Enter your choice: ")

# # # #     if choice == "1":
# # # #         create_file()
# # # #     elif choice == "2":
# # # #         read_file()
# # # #     elif choice == "3":
# # # #         update_file()
# # # #     elif choice == "4":
# # # #         clear_file()
# # # #     elif choice == "5":
# # # #         delete_file()
# # # #     elif choice == "6":
# # # #         print("Thank You!")
# # # #         break
# # # #     else:
# # # #         print("Invalid Choice!")

# # # # import pandas as pd

# # # # a = [8, 7, 9, 6]

# # # # marks = pd.Series(a)

# # # # print(marks)

# # # # import pandas as pd

# # # # a = {
# # # #     "Ram": 80,
# # # #     "Shyam": 75,
# # # #     "Mohan": 90
# # # # }

# # # # marks = pd.Series(a , index=["x", "y", "z"])

# # # # print(marks)

# # # # import pandas as pd

# # # # data = {
# # # #     "Name": ["Ram", "Shyam", "Mohan"],
# # # #     "Marks": [80, 75, 90],
# # # #     "Age": [18, 19, 18]
# # # # }

# # # # df = pd.DataFrame(data)

# # # # print(df)

# # # # import pandas as pd

# # # # data = {
# # # #     "Employee_ID": ["E101","E102","E103","E104","E105",
# # # #                     "E106","E107","E108","E109","E110"],

# # # #     "Name": ["Rahul Sharma","Priya Verma","Amit Kumar","Neha Singh",
# # # #              "Rohan Mehta","Sneha Gupta","Arjun Malhotra",
# # # #              "Kavya Nair","Ankit Jain","Meera Kapoor"],

# # # #     "Department": ["IT","HR","Finance","IT","Management",
# # # #                    "Finance","IT","Management","HR","Finance"],

# # # #     "Age": [25,30,35,28,40,32,27,45,29,38],

# # # #     "Experience": [2,5,8,3,12,6,3,15,4,10],

# # # #     "Salary": [35000,50000,75000,42000,120000,
# # # #                65000,40000,150000,48000,90000],

# # # #     "City": ["Delhi","Gurgaon","Noida","Gurgaon","Delhi",
# # # #              "Noida","Gurgaon","Delhi","Gurgaon","Noida"]
# # # # }

# # # # df = pd.DataFrame(data)

# # # # df.to_csv("employee_dataset.csv", index=False)

# # # # print("=" * 80)
# # # # print("EMPLOYEE DATASET CREATED SUCCESSFULLY")
# # # # print("=" * 80)

# # # # print("\n1. COMPLETE DATAFRAME\n")
# # # # print(df)

# # # # print("\n" + "=" * 80)
# # # # print("2. FIRST 5 ROWS (HEAD)")
# # # # print("=" * 80)
# # # # print(df.head())

# # # # print("\n" + "=" * 80)
# # # # print("3. LAST 5 ROWS (TAIL)")
# # # # print("=" * 80)
# # # # print(df.tail())

# # # # print("\n" + "=" * 80)
# # # # print("4. DATAFRAME INFORMATION")
# # # # print("=" * 80)
# # # # df.info()

# # # # print("\n" + "=" * 80)
# # # # print("5. DATAFRAME USING TO_STRING()")
# # # # print("=" * 80)
# # # # print(df.to_string(index=False))

# # # # print("\n" + "=" * 80)
# # # # print("ALL PANDAS OPERATIONS COMPLETED SUCCESSFULLY")
# # # # print("=" * 80)

# # # # import numpy as np

# # # # a = np.arange(1, 37)

# # # # matrix = a.reshape(6, 6)

# # # # print("6x6 Matrix:")
# # # # print(matrix)

# # # # print("\nShape:")
# # # # print(matrix.shape)

# # # # print("\nDimension:")
# # # # print(matrix.ndim)

# # # # print("\nTotal Elements:")
# # # # print(matrix.size)

# # # # print("\nData Type:")
# # # # print(matrix.dtype)

# # # # new_matrix = matrix.reshape(3, 12)

# # # # print("\n3x12 Matrix:")
# # # # print(new_matrix)

# # # # import numpy as np

# # # # a = np.arange(1, 101).reshape(10, 10)

# # # # print(a)

# # # # # print(a[0])

# # # # # print(a[-1])

# # # # # print(a[:, 0])

# # # # # print(a[:, -1])

# # # # # print(a[1:5, 2:7])

# # # # # print(a[1::2, 1::2])

# # # # # print(a[0::2, 0::2])

# # # # print(a[::-1, ::-1])

# # # # print(a[::-1, :])

# # # # print(a[:, ::-1])

# # # # import numpy as np

# # # # a = np.arange(1, 26).reshape(5, 5)

# # # # a = a.astype(str)      # convert numbers to strings

# # # # a[1:4, 1:4] = ' '

# # # # print(a)

# # # # import numpy as np

# # # # a = np.arange(1, 26).reshape(5, 5).astype(str)

# # # # b = np.concatenate((a[:, :1], np.full((5, 3), ''), a[:, 4:]), axis=1)

# # # # print(b)

# # # # import numpy as np

# # # # a = np.arange(1, 26).reshape(5, 5).astype(str)

# # # # a = np.concatenate((a[:, :1], a[:, 4:]), axis=1)

# # # # print(a)

# # # # import numpy as np

# # # # marks = np.array([45, 67, 89, 32, 90, 55, 76])

# # # # result = np.select(
# # # #     [marks < 40,
# # # #      (marks >= 40) & (marks <= 59),
# # # #      (marks >= 60) & (marks <= 79),
# # # #      (marks >= 80) & (marks <= 89),
# # # #      marks >= 90],
# # # #     [0, 1, 2, 3, 4]
# # # # )

# # # # print(result)

# # # # import numpy as np

# # # # a = np.arange(1,26).reshape(5,5).astype(str)

# # # # x = np.array([['6','','','','10'],
# # # #               ['11','','','','15'],
# # # #               ['16','','','','20']])

# # # # result = np.concatenate((a[:1], x, a[4:]))

# # # # print(result)           

# # # # import numpy as np

# # # # sales = np.array([12000, 45000, 67000, 15000, 54000, 89000])

# # # # print(sales[sales > 50000])

# # # # print(sales[(sales >= 20000) & (sales <= 60000)])

# # # # print(sales[(sales < 20000) | (sales > 80000)])

# # # # sales[sales > 60000] = 60000

# # # # print(sales)

# # # # import numpy as np

# # # # marks = np.array([45, 67, 89, 32, 90, 55, 76])

# # # # result = np.where(marks >= 40, 1, 0)
# # # # result = np.where(marks >= 40, "Pass", "Fail")

# # # # print(result)

# # # # import numpy as np

# # # # marks = np.array([45, 67, 89, 32, 90, 55, 76])

# # # # result = np.where(marks >= 40, "Pass", "Fail")

# # # # print("Result:", result)
# # # # print("Min marks:", np.min(marks))
# # # # print("Max marks:", np.max(marks))
# # # # print("Index min", np.argmin(marks))
# # # # print("Index max:", np.argmax(marks))

# # # # import numpy as np

# # # # a = np.array([[100, 200, 300],
# # # #               [400, 500, 600],
# # # #               [700, 800, 900]])

# # # # increase = np.array([1.10, 1.20, 1.30])

# # # # result = a * increase

# # # # print(result)

# # # # import numpy as np

# # # # d = np.array([10, 20, 30, np.nan, 40, np.nan, 60])

# # # # missing = np.isnan(d).sum()
# # # # print("Missing values:", missing)

# # # # mean_value = np.nanmean(d)
# # # # print("Mean:", mean_value)

# # # # d[np.isnan(d)] = mean_value

# # # # print("Updated array:", d)
     
# # # # import numpy as np

# # # # a = np.array([[[1,2,3],[4,5,6]],
# # # #               [[7,8,9],[10,11,12]]])

# # # # print(a.reshape(-1,3)[1:])  

# # # # b = np.concatenate((a[0,1:], a[1]))

# # # # print(b)

# # # import numpy as np

# # # marks = np.array([
# # #     [78, 85, 90, 66],
# # #     [45, 56, 72, 80],
# # #     [90, 92, 88, 95],
# # #     [33, 40, 45, 50],
# # #     [67, 73, 70, 65]
# # # ])

# # # total = np.sum(marks, axis=1)

# # # average = np.mean(marks, axis=1)

# # # subject_avg = np.mean(marks, axis=0)

# # # highest_total_student = np.argmax(total)

# # # highest_total_marks = np.max(total)

# # # highest_avg_subject = np.argmax(subject_avg)

# # # highest_subject_average = np.max(subject_avg)

# # # students_above_75 = np.where(average > 75)[0]

# # # below_40 = np.where(np.any(marks < 40, axis=1))[0] + 1

# # # above_90 = np.where(np.any(marks > 90, axis=1))[0] + 1

# # # print("Total ")
# # # print(total)

# # # print("\nAverage")
# # # print(average)

# # # print("\n average:")
# # # print(subject_avg)

# # # print("\n highest total marks:")
# # # print(" number:", highest_total_student + 1)
# # # print("Total marks:", highest_total_marks)

# # # print("\nSubject with highest average:")
# # # # print("Subject number:", highest_avg_subject + 1)
# # # # print("Average marks:", highest_subject_average)

# # # # print("\nStudents whose average is greater than 75:")
# # # # print(students_above_75 + 1)

# # # # print("Students scoring below 40 in at least one subject:")
# # # # print(below_40)

# # # # print("\nStudents scoring above 90 in at least one subject:")
# # # # print(above_90)

# # # # highest = np.max(marks, axis=1)
# # # # lowest = np.min(marks, axis=1)

# # # # print("Highest marks of each student:")
# # # # print(highest)

# # # # print("\nLowest marks of each student:")
# # # # print(lowest)

# # # import pandas as pd

# # # df = pd.read_csv('ex6 (1).csv')
# # # print(df.head(61))
# # # df.tail()

# # # import pandas as pd

# # # data = {
# # #     "Name": ["Vansh", "Riya", "Aman"],
# # #     "Age": [19, 18, 20],
# # #     "Marks": [85, 92, 78]
# # # }

# # # df = pd.DataFrame(data)

# # # print(df)

# # # import pandas as pd
# # # import numpy as np

# # # a = [12, np.nan, 14, np.nan, 20, 13, 24, 12, 23, 15]

# # # h = [130, np.nan, 550, 145, 123, np.nan, np.nan, np.nan, 145, 121]

# # # g = ['Male', np.nan, 'Female', 'Female', 'Male',
# # #      'Female', 'Female', np.nan, 'Male', 'Male']

# # # # Check lengths
# # # print(len(a), len(h), len(g))

# # # Create DataFrame
# # # df = pd.DataFrame({
# # #     "Age": a,
# # #     "Height": h,
# # #     "Gender": g
# # # })
# # # nan_percent = df.isnull().mean() * 100
# # # print(df)

# # # import socket

# # # hostname = socket.gethostname()
# # # ip_address = socket.gethostbyname(hostname)

# # # print("Hostname:", hostname)
# # # print("Your IP address:", ip_address)

# # import pandas as pd

# # # data = {
# # #     "Student": ["Aman", "Riya", "Vansh", "Neha"],
# # #     "Weight": ["52 kg", "45 kg", "60 kg", "50 kg"],
# # #     "Height": ["165 cm", "158 cm", "172 cm", "160 cm"]
# # # }

# # # df = pd.DataFrame(data)

# # # print (df)
# # # for i in range(len(df)):
# # #     df.loc[i, "Weight"] = df.loc[i, "Weight"].replace(" kg", "")
# # #     df["Height"] = df["Height"].str.replace(" cm", "")
    
# # # print(df)

# # data = {
# #     "Company": ["TCS", "Infosys", "Wipro", "HCL", "Google", "Microsoft", "Amazon"],
# #     "Person": ["Aman", "Riya", "Vansh", "Neha", "Arjun", "Priya", "Rahul"],
# #     "Sales": [50000, 62000, 4500000000, 70000, 120000, 98000, 110000]
# # }

# # df = pd.DataFrame(data)
# # df["Company_Length"] = df["Company"].str.len()
# # df["Company_Length_person"] = df["Person"].str.len()
# # # df["More"] = ["Yes" if x > 70000 else "No" for x in df["Sales"]]
# # df["More_Than_70000"] = df["Sales"].apply(lambda x: "Yes" if x > 70000 else "No")
# # print(df)

# # import pandas as pd
# # import numpy as np

# # d = {
# #     'age': [12, np.nan, 14, np.nan, 26, 12, 13, 24, 12, 23],
# #     'height': [130, np.nan, 550, 145, 123, np.nan, np.nan, np.nan, 145, 121],
# #     'gender': ['Male', np.nan, 'Female', 'Female', 'Female',
# #                np.nan, np.nan, np.nan, 'Male', 'Male'],
# #     'Pregnant': ['no', 'yes', 'no', 'no', 'no',
# #                  'yes', 'yes', 'no', 'no', 'no']
# # }

# # df = pd.DataFrame(d)
# # df['gender'] = df['gender'].fillna(df['gender'].mode()[1])

# # df.loc[df['Pregnant'] == 'yes', 'gender'] = 'Female'
# # print(df['gender'])
# # df.loc[df['Pregnant'] == 'yes', 'gender'] = 'Female'
# # df.loc[(df['gender'].isnull()) & (df['Pregnant'] == 'yes'), 'gender'] = 'Female'
# # print(df)

# # First DataFrame
# # df1 = pd.DataFrame({
# #     'A': ['A0', 'A1', 'A2', 'A3'],
# #     'B': ['B0', 'B1', 'B2', 'B3'],
# #     'C': ['C0', 'C1', 'C2', 'C3'],
# #     'D': ['D0', 'D1', 'D2', 'D3']
# # }, index=[0, 1, 2, 3])

# # print("df1")
# # print(df1)

# # # Second DataFrame
# # df2 = pd.DataFrame({
# #     'A': ['A4', 'A5', 'A6', 'A7'],
# #     'B': ['B4', 'B5', 'B6', 'B7'],
# #     'C': ['C4', 'C5', 'C6', 'C7'],
# #     'D': ['D4', 'D5', 'D6', 'D7']
# # }, index=[4, 5, 6, 7])

# # print("\ndf2")
# # print(df2)

# # # Third DataFrame
# # df3 = pd.DataFrame({
# #     'A': ['A8', 'A9', 'A10', 'A11'],
# #     'B': ['B8', 'B9', 'B10', 'B11'],
# #     'C': ['C8', 'C9', 'C10', 'C11'],
# #     'D': ['D8', 'D9', 'D10', 'D11']
# # }, index=[8, 9, 10, 11])

# # print("\ndf3")
# # print(df3)

# # # Fourth DataFrame
# # df4 = pd.DataFrame({
# #     'E': ['E0', 'E1', 'E2', 'E3'],
# #     'F': ['F0', 'F1', 'F2', 'F3'],
# #     'G': ['G0', 'G1', 'G2', 'G3'],
# #     'H': ['H0', 'H1', 'H2', 'H3']
# # })

# # print("\ndf4")
# # print(df4)

# # # DataFrame X
# # X = pd.DataFrame({
# #     'Key': ['k0', 'k8', 'k2', 'k3'],
# #     'A': ['A0', 'A1', 'A2', 'A3'],
# #     'B': ['B0', 'B1', 'B2', 'B3']
# # })

# # print("\nX")
# # print(X)

# # # DataFrame Y
# # Y = pd.DataFrame({
# #     'Key': ['k0', 'k1', 'k2', 'k3'],
# #     'C': ['C0', 'C1', 'C2', 'C3'],
# #     'D': ['D0', 'D1', 'D2', 'D3']
# # })

# # result = pd.concat([df3, df2, df1], ignore_index=True)
# # print(result)
# # print("\nY")
# # print(Y)

# # =========================================================
# # POKEMON DATA ANALYSIS USING PANDAS & NUMPY
# # =========================================================

# # # Import libraries

# # # ---------------------------------------------------------
# # # Read the CSV file
# # # ---------------------------------------------------------
# # df = pd.read_csv("pokemon.csv")

# # # Display first 5 rows
# # print("First 5 rows")
# # print(df.head())

# # # ---------------------------------------------------------
# # # Basic information about dataset
# # # ---------------------------------------------------------
# # print("\nShape of dataset (rows, columns)")
# # print(df.shape)

# # print("\nTotal elements")
# # print(df.size)

# # print("\nColumn names")
# # print(df.columns)

# # print("\nDataset information")
# # print(df.info())

# # # ---------------------------------------------------------
# # # Statistical summary
# # # ---------------------------------------------------------
# # print("\nStatistical summary of numeric columns")
# # print(df.describe())

# # print("\nStatistical summary of all columns")
# # print(df.describe(include="all"))

# # # ---------------------------------------------------------
# # # Mean, median and standard deviation
# # # ---------------------------------------------------------
# # print("\nMean of numeric columns")
# # print(df.mean(numeric_only=True))

# # print("\nMedian of numeric columns")
# # print(df.median(numeric_only=True))

# # print("\nStandard deviation")
# # print(df.std(numeric_only=True))

# # # ---------------------------------------------------------
# # # Percentiles (25%, 50%, 75%)
# # # FIXED: remove boolean column Legendary
# # # ---------------------------------------------------------
# # num_df = df.select_dtypes(include=['int64', 'float64'])

# # print("\nPercentiles")
# # print(num_df.quantile([0.25, 0.50, 0.75]))

# # # ---------------------------------------------------------
# # # Check null values
# # # ---------------------------------------------------------
# # print("\nNull values count")
# # print(df.isnull().sum())

# # # Null values percentage
# # print("\nNull values percentage")
# # print(((df.isnull().sum() / len(df)) * 100).round(2))

# # # ---------------------------------------------------------
# # # Remove unnecessary column
# # # ---------------------------------------------------------
# # if "#" in df.columns:
# #     df.drop(columns=["#"], inplace=True)

# # print("\nColumns after dropping #")
# # print(df.columns)

# # # ---------------------------------------------------------
# # # Access rows using iloc
# # # ---------------------------------------------------------
# # print("\nFirst row")
# # print(df.iloc[0])

# # print("\nFirst 5 rows")
# # print(df.iloc[0:5])

# # print("\nRows 0-4 and columns 0-2")
# # print(df.iloc[0:5, 0:3])

# # # ---------------------------------------------------------
# # # Unique values
# # # ---------------------------------------------------------
# # print("\nUnique Type 1 values")
# # print(df["Type 1"].unique())

# # print("\nNumber of unique Type 1 values")
# # print(df["Type 1"].nunique())

# # # ---------------------------------------------------------
# # # Value counts
# # # ---------------------------------------------------------
# # print("\nCount of each Type 1")
# # print(df["Type 1"].value_counts())

# # print("\nLegendary count")
# # print(df["Legendary"].value_counts())

# # # ---------------------------------------------------------
# # # Sorting data
# # # ---------------------------------------------------------
# # print("\nPokemon sorted by HP")
# # print(df.sort_values(by="HP").head())

# # print("\nPokemon sorted by Attack descending")
# # print(df.sort_values(by="Attack", ascending=False).head())

# # # ---------------------------------------------------------
# # # Set index and reset index
# # # ---------------------------------------------------------
# # df_indexed = df.set_index("Name")

# # print("\nData with Name as index")
# # print(df_indexed.head())

# # df_reset = df_indexed.reset_index(drop=False)

# # print("\nReset index")
# # print(df_reset.head())

# # # ---------------------------------------------------------
# # # Select specific columns
# # # ---------------------------------------------------------
# # selected_cols = ["Name", "Type 1", "HP", "Attack", "Defense"]

# # print("\nSelected columns")
# # print(df[selected_cols].head())

# # # ---------------------------------------------------------
# # # Filtering data
# # # ---------------------------------------------------------
# # print("\nPokemon with HP > 100")
# # print(df[df["HP"] > 100].head())

# # print("\nFire type Pokemon")
# # print(df[df["Type 1"] == "Fire"].head())

# # print("\nFire type Pokemon with Attack > 100")
# # print(df[(df["Type 1"] == "Fire") & (df["Attack"] > 100)].head())

# # # ---------------------------------------------------------
# # # GroupBy and aggregation
# # # ---------------------------------------------------------
# # print("\nAverage HP by Type 1")
# # print(df.groupby("Type 1")["HP"].mean().sort_values(ascending=False))

# # print("\nHP and Attack statistics by Type 1")
# # print(
# #     df.groupby("Type 1")[["HP", "Attack"]]
# #       .agg(["mean", "max", "min"])
# # )

# # # ---------------------------------------------------------
# # # Create Total stats column
# # # ---------------------------------------------------------
# # stats_cols = ["HP", "Attack", "Defense", "Sp. Atk", "Sp. Def", "Speed"]

# # df["Total"] = df[stats_cols].sum(axis=1)

# # print("\nTop 10 strongest Pokemon by Total")
# # print(df.sort_values("Total", ascending=False).head(10))

# # # ---------------------------------------------------------
# # # Pokemon with maximum values
# # # ---------------------------------------------------------
# # print("\nPokemon with maximum HP")
# # print(df.loc[df["HP"].idxmax()])

# # print("\nPokemon with maximum Speed")
# # print(df.loc[df["Speed"].idxmax()])

# # # ---------------------------------------------------------
# # # Generation analysis
# # # ---------------------------------------------------------
# # print("\nAverage stats by Generation")
# # print(
# #     df.groupby("Generation")[["HP", "Attack", "Defense", "Speed"]]
# #       .mean()
# # )

# # print("\nPokemon count by Generation")
# # print(df["Generation"].value_counts().sort_index())

# # # ---------------------------------------------------------
# # # Legendary Pokemon
# # # ---------------------------------------------------------
# # legendary_df = df[df["Legendary"] == True]

# # print("\nFirst 5 Legendary Pokemon")
# # print(legendary_df.head())

# # print("\nNumber of non-legendary Pokemon")
# # print(len(df[df["Legendary"] == False]))

# # # ---------------------------------------------------------
# # # NumPy operations
# # # ---------------------------------------------------------
# # attack_array = np.array(df["Attack"])

# # print("\nNumPy statistics on Attack")
# # print("Mean :", np.mean(attack_array))
# # print("Max  :", np.max(attack_array))
# # print("Min  :", np.min(attack_array))

# # # ---------------------------------------------------------
# # # Create new columns using NumPy
# # # ---------------------------------------------------------
# # df["HP_Category"] = np.where(df["HP"] >= 100,
# #                              "High HP",
# #                              "Low HP")

# # df["Speed_Category"] = np.where(df["Speed"] >= 100,
# #                                 "Fast",
# #                                 "Slow")

# # print("\nHP Category")
# # print(df[["Name", "HP", "HP_Category"]].head())

# # print("\nSpeed Category")
# # print(df[["Name", "Speed", "Speed_Category"]].head())

# # # ---------------------------------------------------------
# # # Top fastest and strongest Pokemon
# # # ---------------------------------------------------------
# # print("\nTop 5 fastest Pokemon")
# # print(df.nlargest(5, "Speed")[["Name", "Speed"]])

# # print("\nTop 5 highest Attack Pokemon")
# # print(df.nlargest(5, "Attack")[["Name", "Attack"]])

# # # ---------------------------------------------------------
# # # Correlation matrix
# # # ---------------------------------------------------------
# # print("\nCorrelation matrix")
# # print(df[stats_cols].corr())

# # # ---------------------------------------------------------
# # # Save cleaned dataset
# # # ---------------------------------------------------------
# # df.to_csv("pokemon_final.csv", index=False)

# # print("\nFile saved successfully as pokemon_final.csv")

# # import pandas as pd

# # df = pd.read_csv("pokemon.csv")

# # # df["Total"] = df[["HP", "Attack", "Defense", "Sp. Atk", "Sp. Def", "Speed"]].sum(axis=1)

# # # for t, g in df.groupby("Type 1"):
# # #     print("\n", t)
# # #     print(g.sort_values("Total")[["Name", "Total"]].head(5))

# # df["Total"] = df[["HP", "Attack", "Defense", "Sp. Atk", "Sp. Def", "Speed"]].sum(axis=1)

# # top3 = df.sort_values("Total", ascending=False)\
# #          .groupby("Generation")\
# #          .head(3)[["Generation", "Name", "Total"]]

# # print(top3.sort_values("Generation"))

# # import matplotlib.pyplot as plt

# # # Data
# # x = [1, 2, 3, 4, 5]
# # y = [10, 20, 15, 25, 30]

# # # Create figure
# # plt.figure(figsize=(8, 5))

# # # Plot graph
# # plt.plot(x, y, marker='o', linestyle='-', label='Sales')

# # # Title
# # plt.title('Sales Growth Chart')

# # # Axis labels
# # plt.xlabel('Month')
# # plt.ylabel('Sales')

# # # X-axis ticks
# # plt.xticks([1, 2, 3, 4, 5])

# # # Y-axis ticks
# # plt.yticks([0, 10, 20, 30, 40])

# # # Legend
# # plt.legend()

# # # Grid
# # plt.grid(True)

# # # Show graph
# # plt.show()

# # import matplotlib.pyplot as plt

# # # Fruit names
# # x = ['Apple', 'Banana', 'Mango', 'Orange', 'Grapes']

# # # Quantity of fruits
# # y = [10, 15, 8, 12, 6]

# # # Create figure
# # plt.figure(figsize=(8, 5))

# # # Bar graph
# # plt.bar(x, y, label='Fruits')

# # # Title
# # plt.title('Fruit Quantity Bar Graph')

# # # Axis labels
# # plt.xlabel('Fruits')
# # plt.ylabel('Quantity')

# # # X and Y ticks
# # plt.xticks(x)
# # plt.yticks([0, 5, 10, 15, 20])

# # # Legend
# # plt.legend()

# # # Grid
# # plt.grid(True)

# # # Show graph
# # plt.show()
# # import matplotlib.pyplot as plt

# # mobile = ["iPhone 15", "Samsung S24", "OnePlus 12", "Google Pixel 8", "Redmi Note 13"]

# # online_rate = [69999, 74999, 59999, 54999, 18999]

# # offline_rate = [72999, 77999, 62999, 57999, 19999]

# # # plt.figure(figsize=(10, 5))

# # # plt.plot(mobile, online_rate, marker='o', label="Online Rate")
# # # plt.plot(mobile, offline_rate, marker='o', label="Offline Rate")

# # # plt.grid()
# # # plt.xlabel("Mobile")
# # # plt.ylabel("Rate (₹)")
# # # plt.title("Online Rate vs Offline Rate")
# # # plt.legend()

# # # plt.show()

# # # # Online Rate
# # # plt.figure(figsize=(10, 5))
# # # plt.plot(mobile, online_rate, marker='o')
# # # plt.grid()
# # # plt.title("Online Mobile Rates")
# # # plt.xlabel("Mobile")
# # # plt.ylabel("Online Rate")
# # # plt.show()

# # # # Offline Rate
# # # plt.figure(figsize=(10, 5))
# # # plt.plot(mobile, offline_rate, marker='o')
# # # plt.grid()
# # # plt.title("Offline Mobile Rates")
# # # plt.xlabel("Mobile")
# # # plt.ylabel("Offline Rate")
# # # plt.show()
 
# # plt.figure(figsize=(10, 5))
# # plt.plot(mobile, online_rate, marker='o')
# # plt.xticks(rotation=45)
# # plt.grid()
# # plt.title("Online Mobile Rates")
# # plt.xlabel("Mobile")
# # plt.ylabel("Online Rate")
# # plt.show()

# # # Offline Rate
# # plt.figure(figsize=(10, 5))
# # plt.plot(mobile, offline_rate, marker='o')
# # plt.xticks(rotation=45)
# # plt.grid()
# # plt.title("Offline Mobile Rates")
# # plt.xlabel("Mobile")
# # plt.ylabel("Offline Rate")
# # plt.show()

# # import pandas as pd
# # import matplotlib.pyplot as plt

# # df = pd.DataFrame({
# #     'salary': [25000, 30000, 37000, 28000, 39000, 48000, 55000, 52000, 35000, 26000,
# #                27000, 31000, 33000, 29000, 40000, 36000, 34000, 45000, 47000, 50000],
# #     'position': ['data-analyst', 'business-analyst', 'data-scientist', 'business-analyst', 'data-analyst'] * 4,
# #     'age': [22, 25, 29, 24, 30, 35, 40, 36, 28, 22, 23, 25, 26, 24, 31, 29, 27, 33, 35, 38]
# # })

# # # position_count = df['position'].value_counts()

# # plt.figure(figsize=(8, 8))

# # plt.pie(
# #     position_count,
# #     labels=position_count.index,
# #     autopct='%1.1f%%',
# #     startangle=90
# # )

# # plt.title("Percentage of Employees by Position")
# # plt.show()

# # Count each position
# position_count = df['position'].value_counts()

# # Calculate percentage
# percentage = (position_count / len(df)) * 100

# # # Bar chart
# # plt.figure(figsize=(8, 5))

# # plt.bar(percentage.index, percentage.values)

# # plt.xlabel("Position")
# # plt.ylabel("Percentage (%)")
# # plt.title("Percentage of Employees by Position")

# # plt.xticks(rotation=45)
# # plt.grid(axis='y')

# # plt.show()
# # plt.figure(figsize=(8, 5))

# # plt.scatter(df['age'], df['salary'])

# # plt.xlabel("Age")
# # plt.ylabel("Salary")
# # plt.title("Age vs Salary")
# # plt.grid()

# # plt.show()

# import pandas as pd

# # Load CSV file
# df = pd.read_csv("matplotlib_ecommerce_dataset_1200.csv")

# # Show first 5 rows
# # print(df.head())
# import pandas as pd

# df = pd.read_csv("matplotlib_ecommerce_dataset_1200.csv")

# print(df.columns)

# import pandas as pd
# import matplotlib.pyplot as plt

# # Load dataset
# df = pd.read_csv("matplotlib_ecommerce_dataset_1200.csv")

# # Total sales by category
# sales_by_category = df.groupby("Category")["Sales"].sum()

# # Sort from highest to lowest
# sales_by_category = sales_by_category.sort_values(ascending=False)

# # Create bar chart
# plt.figure(figsize=(10, 6))
# plt.bar(sales_by_category.index, sales_by_category.values)

# # Title and labels
# plt.title("Total Sales by Product Category")
# plt.xlabel("Product Category")
# plt.ylabel("Total Sales")

# # Rotate labels
# plt.xticks(rotation=90)

# # Show chart
# plt.tight_layout()
# plt.show()

# import pandas as pd
# import matplotlib.pyplot as plt

# # Load dataset
# df = pd.read_csv("matplotlib_ecommerce_dataset_1200.csv")

# # Top 10 products by total profit
# top_products = df.groupby("Product")["Profit"].sum()

# # Sort from highest to lowest and take top 10
# top_products = top_products.sort_values(ascending=False).head(10)

# # Horizontal bar chart
# plt.figure(figsize=(10, 6))
# plt.barh(top_products.index, top_products.values)

# plt.gca().invert_yaxis()

# # Title and labels
# plt.title("Top 10 Products by Total Profit")
# plt.xlabel("Total Profit")
# plt.ylabel("Product")

# # Show chart
# plt.tight_layout()
# plt.show()

# import pandas as pd
# import matplotlib.pyplot as plt

# # Load dataset
# df = pd.read_csv("matplotlib_ecommerce_dataset_1200.csv")

# # Convert Order_Date to datetime
# df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# # Create month column
# df["Month"] = df["Order_Date"].dt.strftime("%b")

# # Group by month and calculate total sales and profit
# monthly = df.groupby("Month")[["Sales", "Profit"]].sum()

# # Correct month order
# month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
#                "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

# monthly = monthly.reindex(month_order)

# # Plot two lines on the same chart
# plt.figure(figsize=(10, 5))

# plt.plot(monthly.index,
#          monthly["Sales"],
#          marker="o",
#          linewidth=2,
#          label="Monthly Sales")

# plt.plot(monthly.index,
#          monthly["Profit"],
#          marker="s",
#          linewidth=2,
#          label="Monthly Profit")

# # Labels and title
# plt.title("Monthly Sales and Monthly Profit")
# plt.xlabel("Month")
# plt.ylabel("Amount")

# # Grid and legend
# plt.grid(True)
# plt.legend()

# # Show graph
# plt.show()

# import pandas as pd
# import matplotlib.pyplot as plt

# # Load dataset
# df = pd.read_csv("matplotlib_ecommerce_dataset_1200.csv")

# # Create one figure with 4 histograms
# plt.figure(figsize=(12, 8))

# # Histogram for Age
# plt.subplot(2, 2, 1)
# plt.hist(df["Age"], bins=10)
# plt.title("Age Distribution")
# plt.xlabel("Age")
# plt.ylabel("Frequency")

# # Histogram for Sales
# plt.subplot(2, 2, 2)
# plt.hist(df["Sales"], bins=10)
# plt.title("Sales Distribution")
# plt.xlabel("Sales")
# plt.ylabel("Frequency")

# # Histogram for Profit
# plt.subplot(2, 2, 3)
# plt.hist(df["Profit"], bins=10)
# plt.title("Profit Distribution")
# plt.xlabel("Profit")
# plt.ylabel("Frequency")

# # Histogram for Delivery Days
# plt.subplot(2, 2, 4)
# plt.hist(df["Delivery_Days"], bins=10)
# plt.title("Delivery Days Distribution")
# plt.xlabel("Delivery Days")
# plt.ylabel("Frequency")

# # Adjust layout
# plt.tight_layout()

# # Show all histograms in one window
# plt.show()

# import pandas as pd
# import matplotlib.pyplot as plt

# # Load dataset
# df = pd.read_csv("matplotlib_ecommerce_dataset_1200.csv")

# # One histogram with all variables
# plt.figure(figsize=(10, 6))

# plt.hist(df["Age"], bins=15, alpha=0.5, density=True, label="Age")
# plt.hist(df["Sales"], bins=15, alpha=0.5, density=True, label="Sales")
# plt.hist(df["Profit"], bins=15, alpha=0.5, density=True, label="Profit")
# plt.hist(df["Delivery_Days"], bins=15, alpha=0.5, density=True, label="Delivery Days")

# # Title and labels
# plt.title("Combined Histogram")
# plt.xlabel("Value")
# plt.ylabel("Density")

# # Legend and grid
# plt.legend()
# plt.grid(True)

# # Show plot
# plt.show()

# import seaborn as sns
# import matplotlib.pyplot as plt
# print(sns.get_dataset_names())

# tips = sns.load_dataset("tips")
# sns.lineplot(data=tips, x="total_bill", y="tip", hue="sex", style="sex")
# # Line plot graph
# sns.lineplot(
#     data=tips,
#     x="total_bill",
#     y="tip",
#     hue="sex",
#     style="sex",
#     markers=True
# )

# plt.title("Line Plot Graph")
# plt.xlabel("Total Bill")
# plt.ylabel("Tip")
# plt.grid(True)
# plt.show()
# print(tips.head(2))

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("matplotlib_ecommerce_dataset_1200.csv")

# -------------------------------------------------
# 1. Display first 5 rows
# -------------------------------------------------
print("First 5 rows:")
print(df.head())

# -------------------------------------------------
# 2. Find shape of dataset
# -------------------------------------------------
print("\nShape of dataset:")
print(df.shape)

# -------------------------------------------------
# 3. Display all columns
# -------------------------------------------------
print("\nColumns:")
print(df.columns)

# -------------------------------------------------
# 4. Count plot: number of orders for each category
# -------------------------------------------------
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Category")
plt.title("Number of Orders for Each Category")
plt.xticks(rotation=45)
plt.show()

# -------------------------------------------------
# 5. Count plot: number of orders by gender
# -------------------------------------------------
plt.figure(figsize=(6, 5))
sns.countplot(data=df, x="Gender")
plt.title("Number of Orders by Gender")
plt.show()

# -------------------------------------------------
# 6. Count plot: payment mode
# -------------------------------------------------
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Payment_Mode")
plt.title("Payment Mode Count")
plt.xticks(rotation=45)
plt.show()

# -------------------------------------------------
# 7. Count plot: returned vs non-returned orders
# -------------------------------------------------
plt.figure(figsize=(6, 5))
sns.countplot(data=df, x="Returned")
plt.title("Returned vs Non-Returned Orders")
plt.show()

# -------------------------------------------------
# 8. Count plot: orders from each city
# -------------------------------------------------
plt.figure(figsize=(10, 6))
sns.countplot(data=df, x="City")
plt.title("Orders from Each City")
plt.xticks(rotation=45)
plt.show()
