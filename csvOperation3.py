import csv 
fileds = ["empid","empname","gender","department","Role","age","education","salary"]
def create_file():
    with open("employees.csv","w",newline="") as f:
        csvWriter = csv.DictWriter(f,fieldnames=fileds)
        csvWriter.writeheader()
        f.close()

def write_records():
    with open("employees.csv","a",newline="")as f:
        csvWriter = csv.DictWriter(f,fieldnames=fileds)
        emp=dict()
        empid = int(input("enter employe id: "))
        emp.update({"empid":empid})
        empname = input("enter employe name: ")
        emp.update({"empname":empname}) 
        gender  = input("enter employe gender: ")
        if gender in ("male","female"):
            emp.update({"gender":gender})
        else:
            print("invalid gender")
        department = input("enter employe department: ")
        if department in ("boss","saler","logistic","marketing","IT","support","development"):
                    emp.update({"department":department})
        else:
                    print("invalid department")
        Role = input("enter employe Role: ")
        if Role in ("software engineer","franted developer","backend developer","data analysis","sales manager"):
                emp.update({"Role":Role})
        else:
                            print("invalid Role")
        age = int(input("enter employe age: "))
        if age>=20 and age<=50:
                emp.update({"age":age})
        else:
                print("invalid age!")
        education = input("enter employe education: ")
        if education=="12th pass":
                emp.update({"education":education})
        else:
                print("12th fail")
         
        salary = float(input("enter employe salary: "))
        if salary>=10000 and salary<=100000:
               emp.update({"salary":salary})
        else:
                print("invalid salary")


        print(emp)
        csvWriter.writerow(emp)
        f.close() 

# create_file()
#write_records()

def display_records():
        with open("employees.csv","r")as f:
                csvReader = csv.DictReader(f)
                record = list(csvReader)
                if len(record)==0:
                        print("no records")
                else:
                        return record

#print(display_records())


def check_id(id):
        found = False
        all = display_records
        for i in all():
                if id ==int(i["empid"]):
                        print(i)
                        found=True
        if found==False:
                        print("NO RECORDS FOUND !")

#check_id(102)     



def male_salary(g,s):
        records = display_records()
        for r in records:
                if r["gender"]==g and float(r["salary"])>s:
                        print(r)

#male_salary("male",20000)
def ascending():
        records = display_records()
        temp = dict()
        for i in range(len(records)):
                for j in range(i+1,len(records)):
                        if records[i]["empname"]>records[j]["empname"]:
                                temp=records[i]
                                records[i]=records[j]
                                records[j]=temp

        for r in records:
                print(r)                           

#ascending()                


def increment():
        record = display_records()
        for r in record:
                 if r["Role"]=="software engineer":
                        r["salary"]=float(r["salary"])*2

        for r in record:
                print(r)          
increment()                        