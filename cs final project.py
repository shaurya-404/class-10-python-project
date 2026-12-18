import datetime
import os
from tabulate import tabulate
import mysql.connector as ms
from getpass import getpass

while True:
    try:
        with open("pass.txt", "r") as f:
            passwd = f.read()

        con = ms.connect(host="localhost", user="root", password=passwd)
        print("Connection successful.")
        break

    except FileNotFoundError:
        passwd = getpass("Enter the MySQL password: ")
        with open("pass.txt", "w") as f:
            f.write(passwd)

    except ms.Error as e:
        print(f"Incorrect password or connection error. Try again... \n {e}")
        if os.path.exists("pass.txt"):
            os.remove("pass.txt")
cur=con.cursor()

try:
    cur.execute("create database student")
    cur.execute("use student")
except ms.Error as e:
    print(e)

try:
    cur.execute("use student")
except:
    print()

def create_table():
    
    try:
        cur.execute("""
CREATE TABLE student (
    AdmissionNumber INT NOT NULL PRIMARY KEY,
    RollNumber INT,
    Class VARCHAR(3),
    Section CHAR(1),
    Name VARCHAR(255),
    Sex CHAR(1) CHECK (Sex IN ('M', 'F')),
    DateOfBirth DATE,
    MotherName VARCHAR(255),
    FatherName VARCHAR(255),
    Phone VARCHAR(255),
    StreamCode CHAR(2) CHECK (StreamCode IN ('SB', 'SC', 'SE', 'CM', 'CI', 'HU'))
);""")
        cur.execute("""
CREATE TABLE results (
    AdmissionNumber INT NOT NULL PRIMARY KEY,
    RollNumber INT NOT NULL,
    StudentName VARCHAR(50) NOT NULL,
    Sub1Marks INT NOT NULL,
    Sub1Grade VARCHAR(2) NOT NULL,
    Sub2Marks INT NOT NULL,
    Sub2Grade VARCHAR(2) NOT NULL,
    Sub3Marks INT NOT NULL,
    Sub3Grade VARCHAR(2) NOT NULL,
    Sub4Marks INT NOT NULL,
    Sub4Grade VARCHAR(2) NOT NULL,
    Sub5Marks INT NOT NULL,
    Sub5Grade VARCHAR(2) NOT NULL,
    TotalMarks INT NOT NULL,
    AverageMarks FLOAT NOT NULL,
    Division VARCHAR(5) NOT NULL,
    FOREIGN KEY (AdmissionNumber) REFERENCES student(AdmissionNumber)
);""")

        cur.execute("""                   
CREATE TABLE streamtable (
    StreamCode VARCHAR(3),
    Sub1 VARCHAR(50),
    Sub2 VARCHAR(50),
    Sub3 VARCHAR(50),
    Sub4 VARCHAR(50),
    Sub5 VARCHAR(50)
);""")  
        con.commit()
        print("tables added successfully")

        print("do you want to add optional data[yes/no]: ")
        ans=input("enter yes or no: ")
        if ans=="yes":
            print("adding..")

            cur.execute("""insert into student (AdmissionNumber, RollNumber, Class, section, Name, DateOfBirth, MotherName, FatherName, Phone, Sex, StreamCode)
values
(1001, 1, '10', 'A', 'Aarav Kumar', '2005-01-01', 'Anjali Kumar', 'Arjun Kumar', '9123456789', 'M', 'SB'),
(1002, 2, '10', 'A', 'Vivaan Sharma', '2005-02-02', 'Vandana Sharma', 'Vijay Sharma', '9123456780', 'M', 'SE'),
(1003, 3, '10', 'B', 'Aditya Singh', '2005-03-03', 'Asha Singh', 'Amit Singh', '9123456781', 'M', 'CI'),
(1004, 4, '10', 'B', 'Vihaan Reddy', '2005-04-04', 'Vimala Reddy', 'Vinay Reddy', '9123456782', 'M', 'SC'),
(1005, 5, '10', 'C', 'Arjun Yadav', '2005-05-05', 'Anita Yadav', 'Ajay Yadav', '9123456783', 'M', 'CM'),
(1006, 6, '10', 'C', 'Sai Patel', '2005-06-06', 'Seeta Patel', 'Satish Patel', '9123456784', 'M', 'HU'),
(1007, 7, '10', 'D', 'Ayaan Khan', '2005-07-07', 'Amara Khan', 'Ahmed Khan', '9123456785', 'M', 'SB'),
(1008, 8, '10', 'D', 'Krishna Das', '2005-08-08', 'Kamala Das', 'Kishore Das', '9123456786', 'M', 'SE'),
(1009, 9, '10', 'E', 'Ishaan Mehta', '2005-09-09', 'Indira Mehta', 'Ishwar Mehta', '9123456787', 'M', 'CI'),
(1010, 10, '10', 'E', 'Reyansh Joshi', '2005-10-10', 'Radha Joshi', 'Rajesh Joshi', '9123456788', 'M', 'SC'),
(1011, 11, '10', 'F', 'Shiv Sharma', '2005-11-11', 'Suman Sharma', 'Sunil Sharma', '9123456789', 'M', 'CM'),
(1012, 12, '10', 'F', 'Arnav Kapoor', '2005-12-12', 'Anita Kapoor', 'Anil Kapoor', '9123456790', 'M', 'HU'),
(1013, 13, '10', 'A', 'Kabir Nair', '2005-01-13', 'Kavita Nair', 'Karan Nair', '9123456791', 'M', 'SB'),
(1014, 14, '10', 'A', 'Atharv Reddy', '2005-02-14', 'Amrita Reddy', 'Arjun Reddy', '9123456792', 'M', 'SE'),
(1015, 15, '10', 'B', 'Dhruv Singh', '2005-03-15', 'Deepa Singh', 'Dev Singh', '9123456793', 'M', 'CI'),
(1016, 16, '10', 'B', 'Ayaan Thakur', '2005-04-16', 'Anjali Thakur', 'Ajay Thakur', '9123456794', 'M', 'SC'),
(1017, 17, '10', 'C', 'Reyansh Chaudhary', '2005-05-17', 'Ritu Chaudhary', 'Ramesh Chaudhary', '9123456795', 'M', 'CM'),
(1018, 18, '10', 'C', 'Aarav Bhatia', '2005-06-18', 'Anu Bhatia', 'Arvind Bhatia', '9123456796', 'M', 'HU'),
(1019, 19, '10', 'D', 'Vivaan Iyer', '2005-07-19', 'Vani Iyer', 'Vinay Iyer', '9123456797', 'M', 'SB'),
(1020, 20, '10', 'D', 'Aaditya Patel', '2005-08-20', 'Amrita Patel', 'Arun Patel', '9123456798', 'M', 'SE'),
(1021, 21, '10', 'E', 'Sai Gupta', '2005-09-21', 'Seema Gupta', 'Sanjay Gupta', '9123456799', 'M', 'CI'),
(1022, 22, '10', 'E', 'Vihaan Rao', '2005-10-22', 'Vidya Rao', 'Vikram Rao', '9123456800', 'M', 'SC'),
(1023, 23, '10', 'F', 'Arjun Pandey', '2005-11-23', 'Anjali Pandey', 'Ashok Pandey', '9123456801', 'M', 'CM'),
(1024, 24, '10', 'F', 'Ayaan Verma', '2005-12-24', 'Aruna Verma', 'Amit Verma', '9123456802', 'M', 'HU'),
(1025, 25, '10', 'A', 'Kabir Sharma', '2005-01-25', 'Komal Sharma', 'Keshav Sharma', '9123456803', 'M', 'SB'),
(1026, 26, '10', 'A', 'Raghav Chawla', '2005-02-26', 'Rashmi Chawla', 'Ravi Chawla', '9123456804', 'M', 'SE'),
(1027, 27, '10', 'B', 'Arnav Deshmukh', '2005-03-27', 'Anita Deshmukh', 'Anil Deshmukh', '9123456805', 'M', 'CI'),
(1028, 28, '10', 'B', 'Aayush Malhotra', '2005-04-28', 'Anjali Malhotra', 'Arjun Malhotra', '9123456806', 'M', 'SC'),
(1029, 29, '10', 'C', 'Ansh Mehra', '2005-05-29', 'Amrita Mehra', 'Arvind Mehra', '9123456807', 'M', 'CM'),
(1030, 30, '10', 'C', 'Ishaan Anand', '2005-06-30', 'Indira Anand', 'Ishwar Anand', '9123456808', 'M', 'HU'),
(1031, 31, '10', 'D', 'Aryan Joshi', '2005-07-31', 'Anita Joshi', 'Ajay Joshi', '9123456809', 'M', 'SB'),
(1032, 32, '10', 'D', 'Vivaan Kapoor', '2005-08-01', 'Vani Kapoor', 'Vikram Kapoor', '9123456810', 'M', 'SE');""")

            cur.execute("""
insert into results (AdmissionNumber, RollNumber, StudentName, Sub1Marks, Sub1Grade, Sub2Marks, Sub2Grade, Sub3Marks, Sub3Grade, Sub4Marks, Sub4Grade, Sub5Marks, Sub5Grade, TotalMarks, AverageMarks, Division)
values
(1001, 1, 'Aarav Kumar', 85, 'A2', 78, 'B1', 92, 'A1', 88, 'A2', 91, 'A1', 434, 86.8, 'I'),
(1002, 2, 'Vivaan Sharma', 72, 'B1', 67, 'B2', 80, 'B1', 76, 'B2', 83, 'A2', 378, 75.6, 'I'),
(1003, 3, 'Aditya Singh', 59, 'C1', 64, 'C1', 55, 'C2', 62, 'C1', 68, 'C1', 308, 61.6, 'II'),
(1004, 4, 'Vihaan Reddy', 88, 'A2', 92, 'A1', 95, 'A1', 89, 'A2', 84, 'A2', 448, 89.6, 'I'),
(1005, 5, 'Arjun Yadav', 40, 'D', 53, 'C1', 46, 'D', 38, 'D', 52, 'C1', 229, 45.8, 'III'),
(1006, 6, 'Sai Patel', 65, 'B2', 70, 'B2', 78, 'B1', 64, 'C1', 61, 'C1', 338, 67.6, 'II'),
(1007, 7, 'Ayaan Khan', 79, 'B1', 82, 'A2', 85, 'A2', 81, 'A2', 77, 'B1', 404, 80.8, 'I'),
(1008, 8, 'Krishna Das', 90, 'A2', 87, 'A2', 93, 'A1', 89, 'A2', 94, 'A1', 453, 90.6, 'I'),
(1009, 9, 'Ishaan Mehta', 56, 'C1', 60, 'C1', 65, 'B2', 62, 'C1', 58, 'C1', 301, 60.2, 'II'),
(1010, 10, 'Reyansh Joshi', 75, 'B1', 78, 'B1', 74, 'B1', 80, 'B1', 77, 'B1', 384, 76.8, 'I'),
(1011, 11, 'Shiv Sharma', 66, 'B2', 70, 'B2', 64, 'C1', 72, 'B2', 69, 'B2', 341, 68.2, 'II'),
(1012, 12, 'Arnav Kapoor', 82, 'A2', 85, 'A2', 89, 'A2', 81, 'A2', 86, 'A2', 423, 84.6, 'I'),
(1013, 13, 'Kabir Nair', 47, 'D', 53, 'C1', 51, 'C2', 45, 'D', 52, 'C1', 248, 49.6, 'III'),
(1014, 14, 'Atharv Reddy', 93, 'A1', 90, 'A2', 89, 'A2', 92, 'A1', 95, 'A1', 459, 91.8, 'I'),
(1015, 15, 'Dhruv Singh', 67, 'B2', 71, 'B2', 66, 'B2', 68, 'B2', 72, 'B2', 344, 68.8, 'II'),
(1016, 16, 'Ayaan Thakur', 79, 'B1', 82, 'A2', 80, 'B1', 77, 'B1', 85, 'A2', 403, 80.6, 'I'),
(1017, 17, 'Reyansh Chaudhary', 59, 'C1', 65, 'B2', 62, 'C1', 60, 'C1', 64, 'C1', 310, 62.0, 'II'),
(1018, 18, 'Aarav Bhatia', 92, 'A1', 89, 'A2', 95, 'A1', 94, 'A1', 93, 'A1', 463, 92.6, 'I'),
(1019, 19, 'Vivaan Iyer', 73, 'B1', 77, 'B1', 74, 'B1', 70, 'B2', 76, 'B2', 370, 74.0, 'I'),
(1020, 20, 'Aaditya Patel', 84, 'A2', 88, 'A2', 90, 'A2', 87, 'A2', 86, 'A2', 435, 87.0, 'I'),
(1021, 21, 'Sai Gupta', 49, 'D', 55, 'C1', 52, 'C2', 47, 'D', 53, 'C1', 256, 51.2, 'III'),
(1022, 22, 'Vihaan Rao', 81, 'A2', 85, 'A2', 89, 'A2', 80, 'B1', 83, 'A2', 418, 83.6, 'I'),
(1023, 23, 'Arjun Pandey', 67, 'B2', 69, 'B2', 72, 'B2', 66, 'B2', 68, 'B2', 342, 68.4, 'II'),
(1024, 24, 'Ayaan Verma', 93, 'A1', 91, 'A2', 95, 'A1', 94, 'A1', 90, 'A2', 463, 92.6, 'I'),
(1025, 25, 'Kabir Sharma', 72, 'B1', 76, 'B2', 70, 'B2', 74, 'B1', 78, 'B1', 370, 74.0, 'I'),
(1026, 26, 'Raghav Chawla', 56, 'C1', 63, 'C1', 58, 'C1', 61, 'C1', 65, 'B2', 303, 60.6, 'II'),
(1027, 27, 'Arnav Deshmukh', 91, 'A1', 88, 'A2', 85, 'A2', 90, 'A2', 93, 'A1', 447, 89.4, 'I'),
(1028, 28, 'Aayush Malhotra', 78, 'B1', 82, 'A2', 80, 'B1', 79, 'B1', 83, 'A2', 402, 80.4, 'I'),
(1029, 29, 'Ansh Mehra', 84, 'A2', 86, 'A2', 88, 'A2', 85, 'A2', 89, 'A2', 432, 86.4, 'I'),
(1030, 30, 'Ishaan Anand', 61, 'C1', 65, 'B2', 63, 'C1', 60, 'C1', 66, 'B2', 315, 63.0, 'II'),
(1031, 31, 'Aryan Joshi', 92, 'A1', 90, 'A2', 94, 'A1', 91, 'A1', 93, 'A1', 460, 92.0, 'I'),
(1032, 32, 'Vivaan Kapoor', 53, 'C1', 56, 'C1', 54, 'C2', 58, 'C1', 60, 'C1', 281, 56.2, 'III');

""")
            
            cur.execute("""
INSERT INTO streamtable (StreamCode, Sub1, Sub2, Sub3, Sub4, Sub5) VALUES
('CI', 'English', 'Economics', 'Accountancy', 'Business St', 'Informatics Prac'),
('CM', 'English', 'Mathematics', 'Economics', 'Accountancy', 'Business St'),
('HU', 'English', 'History', 'Geography', 'Economics', 'Political Sc'),
('SB', 'English', 'Mathematics', 'Physics', 'Chemistry', 'Biology'),
('SC', 'English', 'Mathematics', 'Physics', 'Chemistry', 'Computer Sc'),
('SE', 'English', 'Mathematics', 'Physics', 'Chemistry', 'Economics');
""")
            print("Added")
        else:
            print("ok continuing...")
    except ms.Error as e:
        print(f"{e}")

def admgen():
    cur.execute("select * from student;")
    data=cur.fetchall()
    admno = 1+int(data[-1][0])
    return admno

    """
    [(1001, 24, 11, 'B', 'TARUNA', 'F', datetime.date(1999, 11, 9), 'ARUNA SHANKER', 'AJAY SHANKER', 3713324, 'CM'), (1002, 25, 11, 'A', 'RAHUL', 'M', datetime.date(2000, 5, 15), 'SITA DEVI', 'RAM KUMAR', 9876543210, 'SE')]
    """

def admchk():
    while True:
        admno=int(input("enter admission number: "))
        cur.execute(f"select * from student where AdmissionNumber={admno}")
        data=cur.fetchall()
        if data:
            data=data[0]
            break
        else:
            print("invalid admno please try again...")
    return admno

def add_student_record():
    adm=admgen()
    while True:
        roll=int(input("enter roll number: "))
        if roll>0:
            break
        else:
            print("invalid roll no.")
    name=input("name of the student: ")
    while True:
            clas=input("enter class: ")
            if (clas in ['1','2','3','4','5','6','7','8','9','10','11','12']) or (clas.upper() in ('UKG','LKG')):
                break
            else:
                print("invalid class")
    sec=input("enter section: ").upper()
    while True:
        sex=input("sex: ")
        if sex in ("M","F"):
            break
        else:
            print("enter either M or F case sensitive.")
    while True:
        dob=input("date of birth(yyyy-mm-dd): ")
        try: 
            datetime.datetime.strptime(dob, "%Y-%m-%d")
            break
        except:
            print("invalid date please Re-enter...")

    mn=input("mother's name: ")
    fn=input("father's name: ")
    while True:
        try:
            phone=int(input("enter phone number: "))
            break
        except:
            print("invalid phone number type please re-enter...")

    while True:
        print("=======================Stream Code Table=======================")
        cur.execute("select * from streamtable")
        data=cur.fetchall()
        for k in data:
            for j in k:
                print(j, end=" ")
            print()
        print()
        smc=input("stream code (case sensitive): ")
        if smc in ("SC","HU","SB","SE","CI","CM"):
            break
        else:
            print()
            print("invalid stream code please refer the following table...")
            print()

    print("record succesfully added")

    cur.execute(f"INSERT INTO student (AdmissionNumber, RollNumber, Class, Section, Name, Sex, DateOfBirth, MotherName, FatherName, Phone, StreamCode) VALUES ({adm}, {roll}, '{clas}', '{sec}', '{name}', '{sex}', '{dob}', '{mn}', '{fn}', {phone}, '{smc}')")
    con.commit()

def del_student_record():
    adm_no=admchk()
    cur.execute(f"SELECT * FROM results WHERE AdmissionNumber = {adm_no}")
    record_exists_in_results = cur.fetchone()
    cur.execute(f"SELECT * FROM student WHERE AdmissionNumber = {adm_no}")
    record_exists_in_student = cur.fetchone()
    if record_exists_in_results or record_exists_in_student:
        cur.execute(f"DELETE FROM results WHERE AdmissionNumber = {adm_no}")
        cur.execute(f"DELETE FROM student WHERE AdmissionNumber = {adm_no}")
        print(f"Record with admission number {adm_no} has been deleted from both tables")
    else:
        print(f"Record with admission number {adm_no} not found in either table")

    con.commit()

def display_table():
    print("1. for student table.")
    print("2. for result table.")
    n=int(input("enter which table you want to see:"))
    if n==1:
        keys_table = ['AdmissionNumber', 'RollNumber', 'Class', 'Section', 'Name', 'Sex', 'DateOfBirth', 'MotherName', 'FatherName', 'Phone', 'StreamCode']
        cur.execute("select * from student;")
        data = cur.fetchall()
    elif n==2:
        keys_table = ['AdmissionNumber', 'RollNumber', 'StudentName', 'Sub1Marks', 'Sub1Grade', 'Sub2Marks', 'Sub2Grade', 'Sub3Marks', 'Sub3Grade', 'Sub4Marks', 'Sub4Grade', 'Sub5Marks', 'Sub5Grade', 'TotalMarks', 'AverageMarks', 'Division']
        cur.execute("select * from results;")
        data = cur.fetchall()
    else:
        print("invalid input")
    print(tabulate(data,headers=keys_table,showindex="always",tablefmt="fancygrid"))

def result_entry():
    while True:
        admno=int(input("enter admission number: "))
        cur.execute(f"select * from student where AdmissionNumber={admno}")
        data=cur.fetchall()
        cur.execute(f"select * from results where AdmissionNumber={admno}")
        d=cur.fetchall()
        if data and (not d):
            data=data[0]
            break
        elif d:
            print("record already exists... try modifying")
            return None
        else:
            print("invalid admission number please retry...")


    print("please enter your marks in respective subjects: ")
    marxlist=[]
    for i in range(1,6):
        while True:
            marx=int(input(f"input you marks in subject {i}: "))
            if 0<=marx<=100:
                break
            else:
                print("invalid marx please Re-enter...")
        marxlist+=[marx]

    roll=data[1]
    name=data[2]

    grade=[]

    for i in marxlist:
        if 91<=i<=100:
            grade+=["A1"]
        elif 81<=i<=90:
            grade+=["A2"]
        elif 71<=i<=80:
            grade+=["B1"]
        elif 61<=i<=70:
            grade+=["B2"]
        elif 51<=i<=60:
            grade+=["C1"]
        elif 41<=i<=50:
            grade+=["C2"]
        elif 31<=i<=40:
            grade+=["D"]
        elif 0<=i<33:
            grade+=["E"]
    
    total = sum(marxlist)
    avg=total/5

    Div=0
    if min(marxlist)>=33:
        if total>=60:
            Div="I"  
        if total>=50 and total<60:
            Div="II"
        if total<50:
            Div="III"
    else:
        c=0
        for i in marxlist:        
            if i<33:
                c+=1
        if c==1:
            Div="CO"
        else:
            Div="FA"

    query = f"""INSERT INTO results (
        AdmissionNumber, RollNumber, StudentName, 
        Sub1Marks, Sub1Grade, Sub2Marks, Sub2Grade, 
        Sub3Marks, Sub3Grade, Sub4Marks, Sub4Grade, 
        Sub5Marks, Sub5Grade, TotalMarks, AverageMarks, Division
    ) VALUES (
        {admno}, {roll}, '{name}', 
        {marxlist[0]}, '{grade[0]}', {marxlist[1]}, '{grade[1]}', 
        {marxlist[2]}, '{grade[2]}', {marxlist[3]}, '{grade[3]}', 
        {marxlist[4]}, '{grade[4]}', {total}, {avg}, '{Div}'
    )"""

    cur.execute(query)
    con.commit()
    print("added successfully")


def search_std_details():

    ANo=admchk()

    query1=f"select * from student where AdmissionNumber={ANo}"
    print("="*100)
    cur.execute(query1)
    rec=cur.fetchone()
    if rec:
        print("Admission Number :", rec[0],end=" || ")
        print("Roll Number :", rec[1])
        print("Class :", rec[2],end=" || ")
        print("Section :", rec[3])
        print("Name :", rec[4])
        print("Sex :", rec[5], end=" || ")
        print("DateOfBirth :", rec[6])
        print("MotherName :", rec[7], end=" || ")
        print("FatherName :", rec[8])
        print("Phone :", rec[9])
        print("StreamCode :",rec[10])

    query2=f"select * from results where AdmissionNumber={ANo}"
    cur.execute(query2)
    print("="*100)
    res=cur.fetchone()
    if res:
        print("Admission Number :", res[0],end=" || ")
        print("Roll Number :", res[1])
        print("StudentName :", res[2])
        print("Sub1Marks :", res[3],"Sub1Grade :",res[4])
        print("Sub2Marks :", res[5],"Sub2Grade :",res[6])
        print("Sub3Marks :", res[7],"Sub3Grade :",res[8])
        print("Sub4Marks :", res[9],"Sub4Grade :",res[10])
        print("Sub5Marks :", res[11],"Sub5Grade :",res[12])
        print("TotalMarks :", res[13], end=" || ")
        print("AverageMarks :", res[14], end=" || ")
        print("Division:", res[15])
    print("="*100)

def get_merit_list():
    cur.execute("select student.admissionnumber,studentName,totalmarks,averagemarks,division,streamcode from student natural join results order by streamcode,totalmarks desc,division;")
    data=cur.fetchall()
    l = []
    rank = 1
    stream=data[0][-1]
    strk=stream
    for record in data:
        stream=record[-1]
        if stream!=strk:
            rank=1
        strk=stream
        k = list(record)
        k=k[::-1]
        k.append(rank) 
        k=k[::-1]   
        l.append(k)       
        rank += 1         

    data=l
    keys = ["Rank","admissionnumber", "studentName", "totalmarks", "averagemarks", "division", "streamcode"]
    tab=tabulate(data,headers=keys,tablefmt="fancygrid")
    n=0
    for i in tab:
        if i=="\n":
            break
        else:
            n+=1
    print("Streamwise Merit list of students".center(n+5,"="))
    print(tab)
    print("=".center(n+5,"="))
    con.commit()

def get_strm_wise_prsnl_info():
    
    query="""
    select * from student order by streamcode
    """
    cur.execute(query)
    data=cur.fetchall()
    keys_table = keys_table = ['AdmissionNumber', 'RollNumber', 'Class', 'Section', 'Name', 'Sex', 'DateOfBirth', 'MotherName', 'FatherName', 'Phone', 'StreamCode']
    tab=tabulate(data,headers=keys_table,tablefmt="fancygrid")
    n=0
    for i in tab:
        if i=="\n":
            break
        else:
            n+=1
    print("Streamwise personel information of students".center(n+5,"="))
    print(tab)
    print("=".center(n+5,"="))
    con.commit()

def get_strm_wise_result_list():
    query="""
    select * from results order by admissionnumber
    """
    cur.execute(query)
    data=cur.fetchall()
    keys_table = ['AdmissionNumber', 'RollNumber', 'StudentName', 'Sub1Marks', 'Sub1Grade', 'Sub2Marks', 'Sub2Grade', 'Sub3Marks', 'Sub3Grade', 'Sub4Marks', 'Sub4Grade', 'Sub5Marks', 'Sub5Grade', 'TotalMarks', 'AverageMarks', 'Division']
    tab=tabulate(data,headers=keys_table,tablefmt="fancygrid")
    n=0
    for i in tab:
        if i=="\n":
            break
        else:
            n+=1
    print("Streamwise result list of students".center(n+5,"="))
    print(tab)
    print("=".center(n+5,"="))
    con.commit()

def report_card_generation():
    admno=admchk()
    cur.execute(f"select * from student where admissionnumber={admno}")
    datastudent=cur.fetchall()[0]
    cur.execute(f"select * from results where admissionnumber={admno}")
    dataresult=cur.fetchall()[0]

    keys=["Subject_name","Max marks","Marks_scored", "Grade"]
    l=[]
    for i in range(1,6):
        l+=[[f"subject{i}","100",dataresult[2+(2*i-1)],dataresult[3+(2*i-1)]]]

    s=0
    for i in range(1,6):
        s+=dataresult[2+(2*i-1)] 

    ld2=["Total",500,f"{s/5}%",f"Division={dataresult[-1]}"]
    l+=[ld2]

    tab=tabulate(l,headers=keys,tablefmt="fancygrid",colalign=("center", "center", "center", "center"))
    

    n=0
    for i in tab:
        if i=="\n":
            break
        else:
            n+=1
    n+=1

    year = str(datetime.datetime.now())[0:4]

    print(f"Terminal Examination Result {year}".center(n+3,"="))
    print(f"Admission Number: {admno}",f"Roll number: {datastudent[1]}".rjust(n+1-(len(f"Admission Number: {admno}"))))
    print(f"Name: {datastudent[4]}",f"Class: {datastudent[2]}-{datastudent[3].upper()}".rjust(n+1-(len(f"Name: {datastudent[4]}"))))
    print(f"Stream: {datastudent[-1]}",f"Date-of-Birth: {datastudent[5]}".rjust(n+1-len(f"Stream: {datastudent[-1]}")))
    print(tab)
    print("=".center(n+5,"="))
    print("Class Teacher","Principal".rjust(n+3-len("Class Teacher")))
    print()
    con.commit()

def modify_result():
    print("enter admission number whose result you want to check. ")
    admno=admchk()
    cur.execute(f"select * from results where admissionnumber={admno}")
    data=cur.fetchall()[0]
    data=list(data)

    print("enter subject number whose marks to be changed...")
    while True:
        subno=int(input("enter number:"))
        if 0<subno<=5:
            newmarx=int(input("please enter the new marx you want to change to: "))
            break
        else:
            print("invalid subject number please enter again...")
    
    data[2+subno]=newmarx
    s=0
    for i in range(1,6):
        s+=data[2+(2*i-1)]
    data[13]=s
    data[14]=s/5

    marxlist=data[3:13:2]
    print(marxlist)
    total=sum(marxlist)

    if min(marxlist)>=33:
        if total>=60:
            Div="I"  
        if total>=50 and total<60:
            Div="II"
        if total<50:
            Div="III"
    else:
        c=0
        for i in marxlist:        
            if i<33:
                c+=1
        if c==1:
            Div="CO"
        else:
            Div="FA"
    
    i=newmarx
    if 91<=i<=100:
        grade="A1"
    elif 81<=i<=90:
        grade="A2"
    elif 71<=i<=80:
        grade="B1"
    elif 61<=i<=70:
        grade="B2"
    elif 51<=i<=60:
        grade="C1"
    elif 41<=i<=50:
        grade="C2"
    elif 31<=i<=40:
        grade="D"
    elif 0<=i<33:
        grade="E"
        
    data[3+subno]=grade
    data[8]=total
    data[-1]=Div

    query=f"UPDATE RESULTS SET sub{subno}marks={data[2+subno]},sub{subno}grade='{data[3+subno]}',totalmarks={data[13]},averagemarks={data[14]},division='{data[-1]}' where admissionnumber={admno}"
    cur.execute(query)
    print("updated successfully")

    con.commit()



def modify_student_data():
    print("""
1. update section of the student.
2. update the phone number of the student.
3. update the stream of the student.
4. update the roll number of the student.
5. correct the gender of the student.(if wrongly inputted during adding.)
6. correct dob of the student.
7. correct mother's name.
8. correct father's name.
9. update class of the student.
10.correct the name of the student.""")
    
    n=int(input("input the corressponding number: "))
    print("admission number of the student whose to be modified...")
    admno=admchk()
    cur.execute(f"select * from student where admissionnumber={admno}")
    data=cur.fetchall()

    if n==1:
        sec=input("enter the section to which changed: ")
        cur.execute(f"update student set section='{sec}' where admissionnumber={admno}")
        print("updated successfully")
    elif n==2:
        phone=input("enter the phone number to which changed: ")
        cur.execute(f"update student set phone={phone} where admissionnumber={admno}")
        print("updated successfully")
    elif n==3:
         while True:
            print("=======================Stream Code Table=======================")
            cur.execute("select * from streamtable")
            data=cur.fetchall()
            for k in data:
                for j in k:
                    print(j, end=" ")
                print()
            print()
            smc=input(" enter stream code to change to: (case sensitive): ")
            if smc in ("SC","HU","SB","SE","CI","CM"):
                break
            else:
                print()
                print("invalid stream code please refer the following table...")
                print()

         cur.execute(f"update student set streamcode='{smc}' where admissionnumber={admno}")
         print("updated successfully")
    elif n==4:
        roll=int(input("enter a roll number: "))
        cur.execute(f"update student set rollnumber={roll} where admissionnumber={admno}")
        print("updated successfully")
    elif n==5:
        while True:
            gen=input("enter correct gender: ")
            if gen in ("M","F"):
                break
            else:
                print("invalid input please try again...")
        cur.execute(f"update student set sex='{gen}' where admissionnumber={admno}")
        print("updated successfully")
    elif n==6:
        while True:
            dob=input("date of birth(yyyy-mm-dd): ")
            try: 
                datetime.datetime.strptime(dob, "%Y-%m-%d")
                break
            except:
                print("invalid date please Re-enter...")
        cur.execute(f"update student set dateofbirth={dob} where admissionnumber={admno}")
        print("updated successfully")
    elif n==7:
        mn=input("enter the mother's name: ")
        cur.execute(f"update student set mothername='{mn}' where admissionnumber={admno}")
        print("updated successfully")
    elif n==8:
        fn=input("enter the mother's name: ")
        cur.execute(f"update student set fathername='{fn}' where admissionnumber={admno}")
        print("updated successfully")
    elif n==9:
        while True:
            clas=input("enter new class: ")
            if (clas in ['1','2','3','4','5','6','7','8','9','10','11','12']) or (clas.upper() in ('UKG','LKG')):
                break
            else:
                print("invalid class")
        cur.execute(f"update student set class='{clas}' where admissionnumber={admno}")
        print("updated successfully")
    elif n==10:
        name=input("enter the correct name:")
        cur.execute(f"update student set name='{name}' where admissionnumber={admno}")
        print("updated successfully")
    else:
        print("invalid input please try again...")


while True:
    print("="*40)
    print("""
1.setup tables on the computer.
2.work with student data.
3.work with student's result data.
4.search for a data.
5.report generations.
6.run custom sql command.
7.display tables.
0.to exit the menu.
""")
    print("="*40)
    
    n=int(input("enter coressponding number: "))
    print("="*40)

    if n==0:
        break

    if n==1:
        create_table()
    elif n==2:
        while True:
            print("""
1. add a record to student table.
2. modify existing record.
3. delete a record from student and result table.
0. to go to previous menu.""")
            num=int(input("enter corressponding value."))
            if num==1:
                add_student_record()
                break
            elif num==2:
                modify_student_data()
                break
            elif num==3:
                del_student_record()
                break
            elif num==0:
                break
            else:
                print("invalid input please try again...")
    
    elif n==3:
        while True:
            print("""
1.to add a result record of a student.
2.to modifiy the result of the student.
0.to go to previous menu.
                """)

            num=int(input("enter a coressponding number: "))

            if num==0:
                break
            elif num==1:
                result_entry()
                break
            elif num==2:
                modify_result()
                break
            else:
                print("invalid input try again...")
    
    elif n==4:
        search_std_details()
    
    elif n==5:
        while True:
            print("""
1. get streamwise personal information of the students.
2. get streamwise result list of the student.
3. get streamwise merit list of the student.
4. get marksheet in ordered format.
 0. switch to preivous menu.    
            """)

            num=int(input("enter coressponding number: "))

            if num==1:
                get_strm_wise_prsnl_info()
                break
            elif num==2:
                get_strm_wise_result_list()
                break
            elif num==3:
                get_merit_list()
                break
            elif num==4:
                report_card_generation()
                break
            elif num==0:
                break
            else:
                print("invalid input try again...")
    
    elif n==6:
        query = input("enter your custom sql query: ")

        try:
            cur.execute(query)
            data=cur.fetchall()
            print(tabulate(data,tablefmt="grid"))
        except:
            print("there is some syntax error in your query.")
    
    elif n==7:
        display_table()
    else:
        print("invalid input please try again...")
    
    con.commit()





























"""
Connection successful.
========================================

1.setup tables on the computer.
2.work with student data.
3.work with student's result data.
4.search for a data.
5.report generations.
6.run custom sql command.
7.display tables.
0.to exit the menu.

========================================
enter coressponding number: 1
========================================
tables added successfully
do you want to add optional data[yes/no]: 
enter yes or no: yes
adding..
Added
========================================

1.setup tables on the computer.
2.work with student data.
3.work with student's result data.
4.search for a data.
5.report generations.
6.run custom sql command.
7.display tables.
0.to exit the menu.

========================================
enter coressponding number: 2
========================================

1. add a record to student table.
2. modify existing record.
3. delete a record from student and result table.
0. to go to previous menu.
enter corressponding value.1
enter roll number: 23
name of the student: karan malhotra
enter class: 12
enter section: F
sex: M
date of birth(yyyy-mm-dd): 2006-02-11
mother's name: jyoti malhotra
father's name: sandeep malhotra
enter phone number: 1234556789
=======================Stream Code Table=======================
CI English Economics Accountancy Business St Informatics Prac 
CM English Mathematics Economics Accountancy Business St 
HU English History Geography Economics Political Sc 
SB English Mathematics Physics Chemistry Biology 
SC English Mathematics Physics Chemistry Computer Sc 
SE English Mathematics Physics Chemistry Economics 

stream code (case sensitive): SB
record succesfully added
========================================

1.setup tables on the computer.
2.work with student data.
3.work with student's result data.
4.search for a data.
5.report generations.
6.run custom sql command.
7.display tables.
0.to exit the menu.

========================================
enter coressponding number: 2
========================================

1. add a record to student table.
2. modify existing record.
3. delete a record from student and result table.
0. to go to previous menu.
enter corressponding value.2

1. update section of the student.
2. update the phone number of the student.
3. update the stream of the student.
4. update the roll number of the student.
5. correct the gender of the student.(if wrongly inputted during adding.)
6. correct dob of the student.
7. correct mother's name.
8. correct father's name.
9. update class of the student.
10.correct the name of the student.
input the corressponding number: 9
admission number of the student whose to be modified...
enter admission number: 1007
enter new class: 12
updated successfully
========================================

1.setup tables on the computer.
2.work with student data.
3.work with student's result data.
4.search for a data.
5.report generations.
6.run custom sql command.
7.display tables.
0.to exit the menu.

========================================
enter coressponding number: 2
========================================

1. add a record to student table.
2. modify existing record.
3. delete a record from student and result table.
0. to go to previous menu.
enter corressponding value.3
enter admission number: 1008
Record with admission number 1008 has been deleted from both tables
========================================

1.setup tables on the computer.
2.work with student data.
3.work with student's result data.
4.search for a data.
5.report generations.
6.run custom sql command.
7.display tables.
0.to exit the menu.

========================================
enter coressponding number: 3
========================================

1.setup tables on the computer.
2.work with student data.
3.work with student's result data.
4.search for a data.
5.report generations.
6.run custom sql command.
7.display tables.
0.to exit the menu.

========================================
enter coressponding number: 3
========================================

1.to add a result record of a student.
2.to modifiy the result of the student.
0.to go to previous menu.

enter a coressponding number: 2
enter admission number whose result you want to check.
enter admission number: 1003
enter subject number whose marks to be changed...
enter number:67
invalid subject number please enter again...
enter number:3
please enter the new marx you want to change to: 67
[59, 67, 55, 62, 68]
updated successfully
========================================

1.setup tables on the computer.
2.work with student data.
3.work with student's result data.
4.search for a data.
5.report generations.
6.run custom sql command.
7.display tables.
0.to exit the menu.

========================================
enter coressponding number: 3
========================================

1.to add a result record of a student.
2.to modifiy the result of the student.
0.to go to previous menu.

enter a coressponding number: 1
enter admission number: 1033
please enter your marks in respective subjects:
input you marks in subject 1: 78
input you marks in subject 2: 56
input you marks in subject 3: 90
input you marks in subject 4: 101
invalid marx please Re-enter...
input you marks in subject 4: 100
input you marks in subject 5: 70
added successfully
========================================

1.setup tables on the computer.
2.work with student data.
3.work with student's result data.
4.search for a data.
5.report generations.
6.run custom sql command.
7.display tables.
0.to exit the menu.

========================================
enter coressponding number: 4
========================================
enter admission number: 1033
====================================================================================================
Admission Number : 1033 || Roll Number : 23
Class : 12 || Section : F
Name : karan malhotra
Sex : M || DateOfBirth : 2006-02-11
MotherName : jyoti malhotra || FatherName : sandeep malhotra
Phone : 1234556789
StreamCode : SB
====================================================================================================
Admission Number : 1033 || Roll Number : 23
StudentName : 12
Sub1Marks : 78 Sub1Grade : B1
Sub2Marks : 56 Sub2Grade : C1
Sub3Marks : 90 Sub3Grade : A2
Sub4Marks : 100 Sub4Grade : A1
Sub5Marks : 70 Sub5Grade : B2
TotalMarks : 394 || AverageMarks : 78.8 || Division: I
====================================================================================================
========================================

1.setup tables on the computer.
2.work with student data.
3.work with student's result data.
4.search for a data.
5.report generations.
6.run custom sql command.
7.display tables.
0.to exit the menu.

========================================
enter coressponding number: 5
========================================

1. get streamwise personal information of the students.
2. get streamwise result list of the student.
3. get streamwise merit list of the student.
4. get marksheet in ordered format.
 0. switch to preivous menu.

enter coressponding number: 1
========================================================Streamwise personel information of students=========================================================
  AdmissionNumber    RollNumber    Class  Section    Name               Sex    DateOfBirth    MotherName       FatherName             Phone  StreamCode
-----------------  ------------  -------  ---------  -----------------  -----  -------------  ---------------  ----------------  ----------  ------------
             1003             3       10  B          Aditya Singh       M      2005-03-03     Asha Singh       Amit Singh        9123456781  CI
             1009             9       10  E          Ishaan Mehta       M      2005-09-09     Indira Mehta     Ishwar Mehta      9123456787  CI
             1015            15       10  B          Dhruv Singh        M      2005-03-15     Deepa Singh      Dev Singh         9123456793  CI
             1021            21       10  E          Sai Gupta          M      2005-09-21     Seema Gupta      Sanjay Gupta      9123456799  CI
             1027            27       10  B          Arnav Deshmukh     M      2005-03-27     Anita Deshmukh   Anil Deshmukh     9123456805  CI
             1005             5       10  C          Arjun Yadav        M      2005-05-05     Anita Yadav      Ajay Yadav        9123456783  CM
             1011            11       10  F          Shiv Sharma        M      2005-11-11     Suman Sharma     Sunil Sharma      9123456789  CM
             1017            17       10  C          Reyansh Chaudhary  M      2005-05-17     Ritu Chaudhary   Ramesh Chaudhary  9123456795  CM
             1023            23       10  F          Arjun Pandey       M      2005-11-23     Anjali Pandey    Ashok Pandey      9123456801  CM
             1029            29       10  C          Ansh Mehra         M      2005-05-29     Amrita Mehra     Arvind Mehra      9123456807  CM
             1006             6       10  C          Sai Patel          M      2005-06-06     Seeta Patel      Satish Patel      9123456784  HU
             1012            12       10  F          Arnav Kapoor       M      2005-12-12     Anita Kapoor     Anil Kapoor       9123456790  HU
             1018            18       10  C          Aarav Bhatia       M      2005-06-18     Anu Bhatia       Arvind Bhatia     9123456796  HU
             1024            24       10  F          Ayaan Verma        M      2005-12-24     Aruna Verma      Amit Verma        9123456802  HU
             1030            30       10  C          Ishaan Anand       M      2005-06-30     Indira Anand     Ishwar Anand      9123456808  HU
             1001             1       10  A          Aarav Kumar        M      2005-01-01     Anjali Kumar     Arjun Kumar       9123456789  SB
             1007             7       12  D          Ayaan Khan         M      2005-07-07     Amara Khan       Ahmed Khan        9123456785  SB
             1013            13       10  A          Kabir Nair         M      2005-01-13     Kavita Nair      Karan Nair        9123456791  SB
             1019            19       10  D          Vivaan Iyer        M      2005-07-19     Vani Iyer        Vinay Iyer        9123456797  SB
             1025            25       10  A          Kabir Sharma       M      2005-01-25     Komal Sharma     Keshav Sharma     9123456803  SB
             1031            31       10  D          Aryan Joshi        M      2005-07-31     Anita Joshi      Ajay Joshi        9123456809  SB
             1033            23       12  F          karan malhotra     M      2006-02-11     jyoti malhotra   sandeep malhotra  1234556789  SB
             1004             4       10  B          Vihaan Reddy       M      2005-04-04     Vimala Reddy     Vinay Reddy       9123456782  SC
             1010            10       10  E          Reyansh Joshi      M      2005-10-10     Radha Joshi      Rajesh Joshi      9123456788  SC
             1016            16       10  B          Ayaan Thakur       M      2005-04-16     Anjali Thakur    Ajay Thakur       9123456794  SC
             1022            22       10  E          Vihaan Rao         M      2005-10-22     Vidya Rao        Vikram Rao        9123456800  SC
             1028            28       10  B          Aayush Malhotra    M      2005-04-28     Anjali Malhotra  Arjun Malhotra    9123456806  SC
             1002             2       10  A          Vivaan Sharma      M      2005-02-02     Vandana Sharma   Vijay Sharma      9123456780  SE
             1014            14       10  A          Atharv Reddy       M      2005-02-14     Amrita Reddy     Arjun Reddy       9123456792  SE
             1020            20       10  D          Aaditya Patel      M      2005-08-20     Amrita Patel     Arun Patel        9123456798  SE
             1026            26       10  A          Raghav Chawla      M      2005-02-26     Rashmi Chawla    Ravi Chawla       9123456804  SE
             1032            32       10  D          Vivaan Kapoor      M      2005-08-01     Vani Kapoor      Vikram Kapoor     9123456810  SE
============================================================================================================================================================
========================================

1.setup tables on the computer.
2.work with student data.
3.work with student's result data.
4.search for a data.
5.report generations.
6.run custom sql command.
7.display tables.
0.to exit the menu.

========================================
enter coressponding number: 5
========================================

1. get streamwise personal information of the students.
2. get streamwise result list of the student.
3. get streamwise merit list of the student.
4. get marksheet in ordered format.
 0. switch to preivous menu.

enter coressponding number: 2
================================================================================================Streamwise result list of students===============================================================================================
  AdmissionNumber    RollNumber  StudentName          Sub1Marks  Sub1Grade      Sub2Marks  Sub2Grade      Sub3Marks  Sub3Grade      Sub4Marks  Sub4Grade      Sub5Marks  Sub5Grade      TotalMarks    AverageMarks  Division
-----------------  ------------  -----------------  -----------  -----------  -----------  -----------  -----------  -----------  -----------  -----------  -----------  -----------  ------------  --------------  ----------
             1001             1  Aarav Kumar                 85  A2                    78  B1                    92  A1                    88  A2                    91  A1                    434            86.8  I
             1002             2  Vivaan Sharma               72  B1                    67  B2                    80  B1                    76  B2                    83  A2                    378            75.6  I
             1003             3  Aditya Singh                59  C1                    64  C1                    67  B2                    62  C1                    68  C1                    311            62.2  I
             1004             4  Vihaan Reddy                88  A2                    92  A1                    95  A1                    89  A2                    84  A2                    448            89.6  I
             1005             5  Arjun Yadav                 40  D                     53  C1                    46  D                     38  D                     52  C1                    229            45.8  III
             1006             6  Sai Patel                   65  B2                    70  B2                    78  B1                    64  C1                    61  C1                    338            67.6  II
             1007             7  Ayaan Khan                  79  B1                    82  A2                    85  A2                    81  A2                    77  B1                    404            80.8  I
             1009             9  Ishaan Mehta                56  C1                    60  C1                    65  B2                    62  C1                    58  C1                    301            60.2  II
             1010            10  Reyansh Joshi               75  B1                    78  B1                    74  B1                    80  B1                    77  B1                    384            76.8  I
             1011            11  Shiv Sharma                 66  B2                    70  B2                    64  C1                    72  B2                    69  B2                    341            68.2  II
             1012            12  Arnav Kapoor                82  A2                    85  A2                    89  A2                    81  A2                    86  A2                    423            84.6  I
             1013            13  Kabir Nair                  47  D                     53  C1                    51  C2                    45  D                     52  C1                    248            49.6  III
             1014            14  Atharv Reddy                93  A1                    90  A2                    89  A2                    92  A1                    95  A1                    459            91.8  I
             1015            15  Dhruv Singh                 67  B2                    71  B2                    66  B2                    68  B2                    72  B2                    344            68.8  II
             1016            16  Ayaan Thakur                79  B1                    82  A2                    80  B1                    77  B1                    85  A2                    403            80.6  I
             1017            17  Reyansh Chaudhary           59  C1                    65  B2                    62  C1                    60  C1                    64  C1                    310            62    II
             1018            18  Aarav Bhatia                92  A1                    89  A2                    95  A1                    94  A1                    93  A1                    463            92.6  I
             1019            19  Vivaan Iyer                 73  B1                    77  B1                    74  B1                    70  B2                    76  B2                    370            74    I
             1020            20  Aaditya Patel               84  A2                    88  A2                    90  A2                    87  A2                    86  A2                    435            87    I
             1021            21  Sai Gupta                   49  D                     55  C1                    52  C2                    47  D                     53  C1                    256            51.2  III
             1022            22  Vihaan Rao                  81  A2                    85  A2                    89  A2                    80  B1                    83  A2                    418            83.6  I
             1023            23  Arjun Pandey                67  B2                    69  B2                    72  B2                    66  B2                    68  B2                    342            68.4  II
             1024            24  Ayaan Verma                 93  A1                    91  A2                    95  A1                    94  A1                    90  A2                    463            92.6  I
             1025            25  Kabir Sharma                72  B1                    76  B2                    70  B2                    74  B1                    78  B1                    370            74    I
             1026            26  Raghav Chawla               56  C1                    63  C1                    58  C1                    61  C1                    65  B2                    303            60.6  II
             1027            27  Arnav Deshmukh              91  A1                    88  A2                    85  A2                    90  A2                    93  A1                    447            89.4  I
             1028            28  Aayush Malhotra             78  B1                    82  A2                    80  B1                    79  B1                    83  A2                    402            80.4  I
             1029            29  Ansh Mehra                  84  A2                    86  A2                    88  A2                    85  A2                    89  A2                    432            86.4  I
             1030            30  Ishaan Anand                61  C1                    65  B2                    63  C1                    60  C1                    66  B2                    315            63    II
             1031            31  Aryan Joshi                 92  A1                    90  A2                    94  A1                    91  A1                    93  A1                    460            92    I
             1032            32  Vivaan Kapoor               53  C1                    56  C1                    54  C2                    58  C1                    60  C1                    281            56.2  III
             1033            23  12                          78  B1                    56  C1                    90  A2                   100  A1                    70  B2                    394            78.8  I
=================================================================================================================================================================================================================================
========================================

1.setup tables on the computer.
2.work with student data.
3.work with student's result data.
4.search for a data.
5.report generations.
6.run custom sql command.
7.display tables.
0.to exit the menu.

========================================
enter coressponding number: 5
========================================

1. get streamwise personal information of the students.
2. get streamwise result list of the student.
3. get streamwise merit list of the student.
4. get marksheet in ordered format.
 0. switch to preivous menu.

enter coressponding number: 3
===================================Streamwise Merit list of students===================================
  Rank    admissionnumber  studentName          totalmarks    averagemarks  division    streamcode
------  -----------------  -----------------  ------------  --------------  ----------  ------------
     1               1027  Arnav Deshmukh              447            89.4  I           CI
     2               1015  Dhruv Singh                 344            68.8  II          CI
     3               1003  Aditya Singh                311            62.2  I           CI
     4               1009  Ishaan Mehta                301            60.2  II          CI
     5               1021  Sai Gupta                   256            51.2  III         CI
     1               1029  Ansh Mehra                  432            86.4  I           CM
     2               1023  Arjun Pandey                342            68.4  II          CM
     3               1011  Shiv Sharma                 341            68.2  II          CM
     4               1017  Reyansh Chaudhary           310            62    II          CM
     5               1005  Arjun Yadav                 229            45.8  III         CM
     1               1018  Aarav Bhatia                463            92.6  I           HU
     2               1024  Ayaan Verma                 463            92.6  I           HU
     3               1012  Arnav Kapoor                423            84.6  I           HU
     4               1006  Sai Patel                   338            67.6  II          HU
     5               1030  Ishaan Anand                315            63    II          HU
     1               1031  Aryan Joshi                 460            92    I           SB
     2               1001  Aarav Kumar                 434            86.8  I           SB
     3               1007  Ayaan Khan                  404            80.8  I           SB
     4               1033  12                          394            78.8  I           SB
     5               1019  Vivaan Iyer                 370            74    I           SB
     6               1025  Kabir Sharma                370            74    I           SB
     7               1013  Kabir Nair                  248            49.6  III         SB
     1               1004  Vihaan Reddy                448            89.6  I           SC
     2               1022  Vihaan Rao                  418            83.6  I           SC
     3               1016  Ayaan Thakur                403            80.6  I           SC
     4               1028  Aayush Malhotra             402            80.4  I           SC
     5               1010  Reyansh Joshi               384            76.8  I           SC
     1               1014  Atharv Reddy                459            91.8  I           SE
     2               1020  Aaditya Patel               435            87    I           SE
     3               1002  Vivaan Sharma               378            75.6  I           SE
     4               1026  Raghav Chawla               303            60.6  II          SE
     5               1032  Vivaan Kapoor               281            56.2  III         SE
=======================================================================================================
========================================

1.setup tables on the computer.
2.work with student data.
3.work with student's result data.
4.search for a data.
5.report generations.
6.run custom sql command.
7.display tables.
0.to exit the menu.

========================================
enter coressponding number: 5
========================================

1. get streamwise personal information of the students.
2. get streamwise result list of the student.
3. get streamwise merit list of the student.
4. get marksheet in ordered format.
 0. switch to preivous menu.

enter coressponding number: 4
enter admission number: 1033
============Terminal Examination Result 2024============
Admission Number: 1033                  Roll number: 23
Name: karan malhotra                        Class: 12-F
Stream: SB                             Date-of-Birth: M
 Subject_name    Max marks    Marks_scored     Grade
--------------  -----------  --------------  ----------
   subject1         100            78            B1
   subject2         100            56            C1
   subject3         100            90            A2
   subject4         100           100            A1
   subject5         100            70            B2
    Total           500          78.8%       Division=I
==========================================================
Class Teacher                                   Principal

========================================

1.setup tables on the computer.
2.work with student data.
3.work with student's result data.
4.search for a data.
5.report generations.
6.run custom sql command.
7.display tables.
0.to exit the menu.

========================================
enter coressponding number: 5
========================================

1. get streamwise personal information of the students.
2. get streamwise result list of the student.
3. get streamwise merit list of the student.
4. get marksheet in ordered format.
 0. switch to preivous menu.

enter coressponding number: 0
========================================

1.setup tables on the computer.
2.work with student data.
3.work with student's result data.
4.search for a data.
5.report generations.
6.run custom sql command.
7.display tables.
0.to exit the menu.

========================================
enter coressponding number: 7
========================================
1. for student table.
2. for result table.
enter which table you want to see:1
      AdmissionNumber    RollNumber    Class  Section    Name               Sex    DateOfBirth    MotherName       FatherName             Phone  StreamCode
--  -----------------  ------------  -------  ---------  -----------------  -----  -------------  ---------------  ----------------  ----------  ------------
 0               1001             1       10  A          Aarav Kumar        M      2005-01-01     Anjali Kumar     Arjun Kumar       9123456789  SB
 1               1002             2       10  A          Vivaan Sharma      M      2005-02-02     Vandana Sharma   Vijay Sharma      9123456780  SE
 2               1003             3       10  B          Aditya Singh       M      2005-03-03     Asha Singh       Amit Singh        9123456781  CI
 3               1004             4       10  B          Vihaan Reddy       M      2005-04-04     Vimala Reddy     Vinay Reddy       9123456782  SC
 4               1005             5       10  C          Arjun Yadav        M      2005-05-05     Anita Yadav      Ajay Yadav        9123456783  CM
 5               1006             6       10  C          Sai Patel          M      2005-06-06     Seeta Patel      Satish Patel      9123456784  HU
 6               1007             7       12  D          Ayaan Khan         M      2005-07-07     Amara Khan       Ahmed Khan        9123456785  SB
 7               1009             9       10  E          Ishaan Mehta       M      2005-09-09     Indira Mehta     Ishwar Mehta      9123456787  CI
 8               1010            10       10  E          Reyansh Joshi      M      2005-10-10     Radha Joshi      Rajesh Joshi      9123456788  SC
 9               1011            11       10  F          Shiv Sharma        M      2005-11-11     Suman Sharma     Sunil Sharma      9123456789  CM
10               1012            12       10  F          Arnav Kapoor       M      2005-12-12     Anita Kapoor     Anil Kapoor       9123456790  HU
11               1013            13       10  A          Kabir Nair         M      2005-01-13     Kavita Nair      Karan Nair        9123456791  SB
12               1014            14       10  A          Atharv Reddy       M      2005-02-14     Amrita Reddy     Arjun Reddy       9123456792  SE
13               1015            15       10  B          Dhruv Singh        M      2005-03-15     Deepa Singh      Dev Singh         9123456793  CI
14               1016            16       10  B          Ayaan Thakur       M      2005-04-16     Anjali Thakur    Ajay Thakur       9123456794  SC
15               1017            17       10  C          Reyansh Chaudhary  M      2005-05-17     Ritu Chaudhary   Ramesh Chaudhary  9123456795  CM
16               1018            18       10  C          Aarav Bhatia       M      2005-06-18     Anu Bhatia       Arvind Bhatia     9123456796  HU
17               1019            19       10  D          Vivaan Iyer        M      2005-07-19     Vani Iyer        Vinay Iyer        9123456797  SB
18               1020            20       10  D          Aaditya Patel      M      2005-08-20     Amrita Patel     Arun Patel        9123456798  SE
19               1021            21       10  E          Sai Gupta          M      2005-09-21     Seema Gupta      Sanjay Gupta      9123456799  CI
20               1022            22       10  E          Vihaan Rao         M      2005-10-22     Vidya Rao        Vikram Rao        9123456800  SC
21               1023            23       10  F          Arjun Pandey       M      2005-11-23     Anjali Pandey    Ashok Pandey      9123456801  CM
22               1024            24       10  F          Ayaan Verma        M      2005-12-24     Aruna Verma      Amit Verma        9123456802  HU
23               1025            25       10  A          Kabir Sharma       M      2005-01-25     Komal Sharma     Keshav Sharma     9123456803  SB
24               1026            26       10  A          Raghav Chawla      M      2005-02-26     Rashmi Chawla    Ravi Chawla       9123456804  SE
25               1027            27       10  B          Arnav Deshmukh     M      2005-03-27     Anita Deshmukh   Anil Deshmukh     9123456805  CI
26               1028            28       10  B          Aayush Malhotra    M      2005-04-28     Anjali Malhotra  Arjun Malhotra    9123456806  SC
27               1029            29       10  C          Ansh Mehra         M      2005-05-29     Amrita Mehra     Arvind Mehra      9123456807  CM
28               1030            30       10  C          Ishaan Anand       M      2005-06-30     Indira Anand     Ishwar Anand      9123456808  HU
29               1031            31       10  D          Aryan Joshi        M      2005-07-31     Anita Joshi      Ajay Joshi        9123456809  SB
30               1032            32       10  D          Vivaan Kapoor      M      2005-08-01     Vani Kapoor      Vikram Kapoor     9123456810  SE
31               1033            23       12  F          karan malhotra     M      2006-02-11     jyoti malhotra   sandeep malhotra  1234556789  SB
========================================

1.setup tables on the computer.
2.work with student data.
3.work with student's result data.
4.search for a data.
5.report generations.
6.run custom sql command.
7.display tables.
0.to exit the menu.

========================================
enter coressponding number: 7
========================================
1. for student table.
2. for result table.
enter which table you want to see:2
      AdmissionNumber    RollNumber  StudentName          Sub1Marks  Sub1Grade      Sub2Marks  Sub2Grade      Sub3Marks  Sub3Grade      Sub4Marks  Sub4Grade      Sub5Marks  Sub5Grade      TotalMarks    AverageMarks  Division
--  -----------------  ------------  -----------------  -----------  -----------  -----------  -----------  -----------  -----------  -----------  -----------  -----------  -----------  ------------  --------------  ----------
 0               1001             1  Aarav Kumar                 85  A2                    78  B1                    92  A1                    88  A2                    91  A1                    434            86.8  I
 1               1002             2  Vivaan Sharma               72  B1                    67  B2                    80  B1                    76  B2                    83  A2                    378            75.6  I
 2               1003             3  Aditya Singh                59  C1                    64  C1                    67  B2                    62  C1                    68  C1                    311            62.2  I
 3               1004             4  Vihaan Reddy                88  A2                    92  A1                    95  A1                    89  A2                    84  A2                    448            89.6  I
 4               1005             5  Arjun Yadav                 40  D                     53  C1                    46  D                     38  D                     52  C1                    229            45.8  III
 5               1006             6  Sai Patel                   65  B2                    70  B2                    78  B1                    64  C1                    61  C1                    338            67.6  II
 6               1007             7  Ayaan Khan                  79  B1                    82  A2                    85  A2                    81  A2                    77  B1                    404            80.8  I
 7               1009             9  Ishaan Mehta                56  C1                    60  C1                    65  B2                    62  C1                    58  C1                    301            60.2  II
 8               1010            10  Reyansh Joshi               75  B1                    78  B1                    74  B1                    80  B1                    77  B1                    384            76.8  I
 9               1011            11  Shiv Sharma                 66  B2                    70  B2                    64  C1                    72  B2                    69  B2                    341            68.2  II
10               1012            12  Arnav Kapoor                82  A2                    85  A2                    89  A2                    81  A2                    86  A2                    423            84.6  I
11               1013            13  Kabir Nair                  47  D                     53  C1                    51  C2                    45  D                     52  C1                    248            49.6  III
12               1014            14  Atharv Reddy                93  A1                    90  A2                    89  A2                    92  A1                    95  A1                    459            91.8  I
13               1015            15  Dhruv Singh                 67  B2                    71  B2                    66  B2                    68  B2                    72  B2                    344            68.8  II
14               1016            16  Ayaan Thakur                79  B1                    82  A2                    80  B1                    77  B1                    85  A2                    403            80.6  I
15               1017            17  Reyansh Chaudhary           59  C1                    65  B2                    62  C1                    60  C1                    64  C1                    310            62    II
16               1018            18  Aarav Bhatia                92  A1                    89  A2                    95  A1                    94  A1                    93  A1                    463            92.6  I
17               1019            19  Vivaan Iyer                 73  B1                    77  B1                    74  B1                    70  B2                    76  B2                    370            74    I
18               1020            20  Aaditya Patel               84  A2                    88  A2                    90  A2                    87  A2                    86  A2                    435            87    I
19               1021            21  Sai Gupta                   49  D                     55  C1                    52  C2                    47  D                     53  C1                    256            51.2  III
20               1022            22  Vihaan Rao                  81  A2                    85  A2                    89  A2                    80  B1                    83  A2                    418            83.6  I
21               1023            23  Arjun Pandey                67  B2                    69  B2                    72  B2                    66  B2                    68  B2                    342            68.4  II
22               1024            24  Ayaan Verma                 93  A1                    91  A2                    95  A1                    94  A1                    90  A2                    463            92.6  I
23               1025            25  Kabir Sharma                72  B1                    76  B2                    70  B2                    74  B1                    78  B1                    370            74    I
24               1026            26  Raghav Chawla               56  C1                    63  C1                    58  C1                    61  C1                    65  B2                    303            60.6  II
25               1027            27  Arnav Deshmukh              91  A1                    88  A2                    85  A2                    90  A2                    93  A1                    447            89.4  I
26               1028            28  Aayush Malhotra             78  B1                    82  A2                    80  B1                    79  B1                    83  A2                    402            80.4  I
27               1029            29  Ansh Mehra                  84  A2                    86  A2                    88  A2                    85  A2                    89  A2                    432            86.4  I
28               1030            30  Ishaan Anand                61  C1                    65  B2                    63  C1                    60  C1                    66  B2                    315            63    II
29               1031            31  Aryan Joshi                 92  A1                    90  A2                    94  A1                    91  A1                    93  A1                    460            92    I
30               1032            32  Vivaan Kapoor               53  C1                    56  C1                    54  C2                    58  C1                    60  C1                    281            56.2  III
31               1033            23  12                          78  B1                    56  C1                    90  A2                   100  A1                    70  B2                    394            78.8  I
========================================

1.setup tables on the computer.
2.work with student data.
3.work with student's result data.
4.search for a data.
5.report generations.
6.run custom sql command.
7.display tables.
0.to exit the menu.

========================================
enter coressponding number: 23
========================================
invalid input please try again...
========================================

1.setup tables on the computer.
2.work with student data.
3.work with student's result data.
4.search for a data.
5.report generations.
6.run custom sql command.
7.display tables.
0.to exit the menu.

========================================
enter coressponding number: 0
========================================
"""
