import csv
choice=input("do you want to add a past student for data or find out your score prediction based off previous student results? if adding past student type a if predicting score type b ")
choice=choice.lower()
choice=choice.strip()
if choice=="a":
    name_input=input("hello what is your name i will add this to my data to learn and help further students")
    score_input=input("what is your latest test score out of 100")
    sleep_input=input("how many hours on average did you sleep a day on average to get that score")
    dictionaryy=[]
    with open("aaaa.csv") as file:
        rowss=list(csv.DictReader(file))
        duplicate=False
        for rows in rowss:
            if name_input == rows["name"] and score_input== rows["score"] and sleep_input == rows["sleep"]:
                duplicate=True
                break
    if duplicate == True:
        print("sorry this data exists already")
    else:
        with open ("aaaa.csv","a", newline="")as file:
            writer=csv.writer(file)
            writer.writerow([name_input,sleep_input,score_input])
        with open("aaaa.csv") as file:
            rows=list(csv.DictReader(file))
            for row in rows:
                sleep_=(row["sleep"])
                name_=row["name"]
                score_=row["score"]
                if sleep_ == "" or score_=="":
                    continue
                else:
                    score_=int(row["score"])
                    sleep_=int(row["sleep"])
                    dictionaryy+=[{
                        "name":name_,
                        "score":score_,
                        "sleep":sleep_
                    }]
        print(dictionaryy)
elif choice == "b":
    student_compare=[]
    name_data=input("what is your name")
    sleep_data=int(input(f"hello {name_data} how many hours do you sleep every day of the week on average"))
    with open("aaaa.csv","r")as file:
        students=list(csv.DictReader(file))
    for student in students:
        student_sleep=student["sleep"]
        student_name=student["name"]
        student_score=student["score"]
        if student_sleep == "" or student_score == "":
            continue
        else:
            student_sleep=int(student["sleep"])
            student_score=int(student["score"])
            student_compareson=abs(student_sleep-sleep_data)
            student_compare+=[{
                "name":student_name,
                "comparison":student_compareson,
                "score":student_score
            }]
    print(student_compare)
else:
    print("sorry that is not an option please choose either a or b")
