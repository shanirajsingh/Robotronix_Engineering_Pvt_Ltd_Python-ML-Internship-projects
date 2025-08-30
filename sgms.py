from os  import system as sys
user_name = input("Enter your name:")
print(f"***{user_name} Welcome to Student Grade Management System ***")
students = {
    "Alice": {"Math": 59, "Science": 59, "English": 59},
    "Bob": {"Math": 72, "Science": 65, "English": 80},
    "Charlie": {"Math": 95, "Science": 98, "English": 92}
}
while True:
    print('Enter 1 to add New Student Data')
    print('Enter 2 to Calculate Total and Average Marks')
    print('Enter 3 to Find Top and Weak Students')
    print('Enter 4 to Search for a Student')
    print('Enter 5 to Display All Students Data')
    print('Enter 6 to Delete Student Data')
    print('Enter 7 for Exit ')#add delete stud. option
    choice = input('Enter choice:')
    if choice == '1':
        sys('clear')
        print("*** Add New Student Data ***")
        while(True):
            s_name = input("Enter Student name:").strip().title()
            mathes_marks = int(input("Enter Mathematices Marks:"))
            science_marks = int(input("Enter Science Marks:"))
            english_marks = int(input("Enter English Marks:"))
            students[s_name] = {"Math":mathes_marks,"Science":science_marks,"English":english_marks}
            print("*** New Student Data Added Successfully ***")
            #print(students)
            x = input("*** Would you like to add another data[Y/N] ***:")
            if "Y" == x.upper():
                continue    
            else:
                break

    elif choice == '2':
        sys('clear')
        total_marks = 0
        grade = ""
        print('*** Calculate Total and Average Marks ***')
        print(f" S_Name | Math | Science | English | Total_Marks |   Per.  | Grade |")
        print("-".center(68,"-"))
        for i in students.keys():
            name = i
            math = students[i]['Math']
            science = students[i]['Science']
            english = students[i]['English']
            for j in students[i]:
                #print(students[i][j])
                total_marks += students[i][j]
            #print(total_marks)
            avg = total_marks / 3
            if avg >= 90:
                grade = "A"
            elif avg >= 80 and avg <= 89 :
                grade = "B"
            elif avg >= 70 and avg <= 79 :
                grade = "C"
            elif avg >= 60 and avg <= 69 :
                grade = "D"
            else:
                grade = "F"
            avg = (f"{avg:.2f}")
            #print(avg)
            
            print(f"{name:<8}|{math:^6}|{science:^9}|{english:^9}|{total_marks:^13}|{avg:^8}%|{grade:^7}|")
            print("-".center(68,"-"))
            total_marks = 0

    
    elif choice == '3':
        sys('clear')
        print('*** Top and Weak Students ***')
        highest_per = 0    
        flag = 0
        for i in students.keys(): #Find Tooper student
            total_marks = 0
            avg = 0
            for j in students[i]:
                #print(students[i][j])
                total_marks += students[i][j]
            #print(total_marks)
            avg = total_marks / 3
            total_marks = 0
            #print(avg)
            if avg > highest_per:
                highest_per = avg

            if avg >= 90:
                grade = "A"
            elif avg >= 80 and avg <= 89 :
                grade = "B"
            elif avg >= 70 and avg <= 79 :
                grade = "C"
            elif avg >= 60 and avg <= 69 :
                grade = "D"
            else:
                grade = "F"

        for i in students.keys(): #Topper_student and weak_students details
            avg = 0
            for j in students[i]:
                #print(students[i][j])
                total_marks += students[i][j]
            #print(total_marks)
            avg = total_marks / 3
            #print(avg)
            if avg == highest_per: #Topper_student details
                name = i
                math = students[i]['Math']
                science = students[i]['Science']
                english = students[i]['English']
                total_marks = total_marks
                avg1 = (f"{avg:.2f}")
                grade = grade
                print("*** Topper Student Details ***")
                print("-".center(69,"-"))
                print(f"| S_Name | Math | Science | English | Total_Marks |   Per.  | Grade |")
                print("-".center(69,"-"))
                print(f"|{name:<8}|{math:^6}|{science:^9}|{english:^9}|{total_marks:^13}|{avg1:^8}%|{grade:^7}|")
                print("-".center(69,"-"))
        
                print()
                print("*** Wick Percentage Students Details (who scored below 40 percentage) ***")
                print("-".center(69,"-"))
                print(f"| S_Name | Math | Science | English | Total_Marks |   Per.  | Grade |")
                print("-".center(69,"-"))
            if avg <= 40:    #weak_students details
                name = i
                math = students[i]['Math']
                science = students[i]['Science']
                english = students[i]['English']
                total_marks = total_marks
                avg2 = (f"{avg:.2f}")
                grade = grade
                
                print(f"|{name:<8}|{math:^6}|{science:^9}|{english:^9}|{total_marks:^13}|{avg2:^8}%|{grade:^7}|")
                print("-".center(69,"-"))
                flag += 1

            total_marks = 0
        if flag == 0:
            var = "There are not found students who score below 40%"
            print(f"|{var:^67}|")
            print("-".center(69,"-"))

    elif choice == '4' :
        sys('clear')
        print ('*** Search for a Student ***')
        while(True):
            total_marks = 0
            s_name = input("Enter Student name:").strip().title()
            flag = 0
            for i in students.keys():
                if i.startswith(s_name):   
                    #if s_name == i:
                    name = i
                    math = students[i]['Math']
                    science = students[i]['Science']
                    english = students[i]['English']
                    for j in students[i]:
                    #   print(students[i][j])
                        total_marks += students[i][j]
                        #print(total_marks)
                        avg = total_marks / 3
                    if avg >= 90:
                        grade = "A"
                    elif avg >= 80 and avg <= 89 :
                        grade = "B"
                    elif avg >= 70 and avg <= 79 :
                        grade = "C"
                    elif avg >= 60 and avg <= 69 :
                        grade = "D"
                    else:
                        grade = "F"
                    avg = (f"{avg:.2f}")
                    #print(avg)
                    print(f" S_Name | Math | Science | English | Total_Marks |   Per.  | Grade |")
                    print("-".center(68,"-"))
                    print(f"{name:<8}|{math:^6}|{science:^9}|{english:^9}|{total_marks:^13}|{avg:^8}%|{grade:^7}|")
                    print("-".center(68,"-"))
                    total_marks = 0
                    flag +=1

            if flag == 0:
                print(f"*** {s_name} NAME NOT FOUND ***")
        
            x = input("Would you like to Search another contact[Y/N]:")
            if "Y" == x.upper():
                continue    
            else:
                break

    elif choice == '5':
        sys('clear')
        print("*** Display All Students Data ***")
        total_marks = 0
        grade = ""
        print('*** Calculate Total and Average Marks ***')
        print(f" S_Name | Math | Science | English | Total_Marks |   Per.  | Grade |")
        print("-".center(68,"-"))
        for i in students.keys():
            name = i
            math = students[i]['Math']
            science = students[i]['Science']
            english = students[i]['English']
            for j in students[i]:
                #print(students[i][j])
                total_marks += students[i][j]
            #print(total_marks)
            avg = total_marks / 3
            if avg >= 90:
                grade = "A"
            elif avg >= 80 and avg <= 89 :
                grade = "B"
            elif avg >= 70 and avg <= 79 :
                grade = "C"
            elif avg >= 60 and avg <= 69 :
                grade = "D"
            else:
                grade = "F"
            avg = (f"{avg:.2f}")
            #print(avg)
            
            print(f"{name:<8}|{math:^6}|{science:^9}|{english:^9}|{total_marks:^13}|{avg:^8}%|{grade:^7}|")
            print("-".center(68,"-"))
            total_marks = 0

    elif choice == '6' :
        sys('clear')
        print ('*** Delete Student Data ***')
        while(True):
            total_marks = 0
            s_name = input("Enter Student name:").strip().title()
            flag = 0
            flag1 = 0
            for i in list(students.keys()):
                if i.startswith(s_name):   
                    #if s_name == i:
                    name = i
                    math = students[i]['Math']
                    science = students[i]['Science']
                    english = students[i]['English']
                    for j in students[i]:
                    #   print(students[i][j])
                        total_marks += students[i][j]
                        #print(total_marks)
                        avg = total_marks / 3
                    if avg >= 90:
                        grade = "A"
                    elif avg >= 80 and avg <= 89 :
                        grade = "B"
                    elif avg >= 70 and avg <= 79 :
                        grade = "C"
                    elif avg >= 60 and avg <= 69 :
                        grade = "D"
                    else:
                        grade = "F"
                    avg = (f"{avg:.2f}")
                    #print(avg)
                    print(f" S_Name | Math | Science | English | Total_Marks |   Per.  | Grade |")
                    print("-".center(68,"-"))
                    print(f"{name:<8}|{math:^6}|{science:^9}|{english:^9}|{total_marks:^13}|{avg:^8}%|{grade:^7}|")
                    print("-".center(68,"-"))
                    total_marks = 0


                    s_name1 = input("Enter Student name for delete operation:").strip().title()
                    if s_name1 in students:
                        del students [s_name1]
                        print(f"*** {s_name1}'s DATA DELETED SUCCESSFULLY ***") 
                        flag1 += 1
                    if flag1 == 0:
                        print(f"*** {s_name1}'s DATA NOT FOUND ***")
                    
            if flag == 0:
                print(f"*** {s_name} NAME NOT FOUND ***")
        
            x = input("Would you like to Delete another contact[Y/N]:")
            if "Y" == x.upper():
                continue    
            else:
                break
        
    elif choice == '7' :
        print ('** Exit for code ***')
        break

    else:
        print('Choose the correct option from menu')
    