print("Welcome to the student data organizer!\n")
tuple = ()
set = set()
dict = {}
Student_records_list = []


while True:
  
 print("Select an option: ")
 print("1.Add Student")
 print("2.Display All Students")
 print("3.Update Student Info")
 print("4.Delete Student")
 print("5.Display Subjects Offered")
 print("6.Exit")
 choice = input("Enter your choice: ")

 match choice:
  case "1":
    print("Enter Student details:")
    studentid = int(input("Student ID: "))
    Name = input("Name: ")
    Age = int(input("Age: "))
    Grade = (input("Grade: "))
    DOB = input("Date of Birth (YYYY-MM-DD): ")
    Subjects = input("Subjects (comma-seperated): ")
    subjects2 = Subjects.split(",")
    set = subjects2

    

    dict = {
      "Studentid":studentid,
      "Name":Name,
      "Age":Age,
      "Grade":Grade,
      "DOB":DOB,
      "Subjects":Subjects
    }

    Student_records_list.append(dict)
    tuple = (studentid , DOB)
    set = subjects2

    print("\nStudent added successfully!")

  case "2":
    print("---Display All Students ---\n")

    if len(Student_records_list) == 0:
      print("No Student data found ")
    else:
      for s in Student_records_list:
       #print(f"Studentid: {s["studentid"]} | Name: {s["Name"]} | Age: {s["Age"]} | Grade: {s["Grade"]} | Subjects: {s["Subjects"]}")
       print(f"Studentid: {s['Studentid']} | Name: {s['Name']} | Age: {s['Age']} | Grade: {s['Grade']} | Subjects: {s['Subjects']}\n")


  case "3":
     print("---Update student Information----")
     if len(Student_records_list) == 0:
       print("No student found")
     else:
       sid = int(input("Enter Studentid of a student: "))

       for s in Student_records_list:
         if s['Studentid'] != 0:
           print("Enter new details: \n")

           s['Age'] = int(input("Enter new age: "))
           s['Subjects'] = input("Enter subjects: ")

           print("\nStudent updates successfully!\n")
           break
         else:
           print("Student not found")


  case "4":
   print("---Delete Student----")

   if len(Student_records_list) == 0:
      print("No student data found")
   else:
      sid = int(input("Enter Student ID to delete: "))

      for i in range(len(Student_records_list)):
         if Student_records_list[i]["Studentid"] == sid:
            del Student_records_list[i]
            print("Student deleted successfully!")
            break
      else:
         print("Student not found")

          
  case "5":
     print("\nSubjects Offered:\n")
     if len(set) == 0:
        print("No subjects found")
     else:
        print(", ".join(set))


     
  case "6":
     print("\nThank you for using the program!\n")
     break
   
  case _:
     print("\n---Invalid Choice---\n")
     
      



             

