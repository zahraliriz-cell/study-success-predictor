import csv
choice=input("do you want to add a past student for data or find out your score prediction based off your sleep type a for past student data and b for prediction")
choice=choice.lower()
choice=choice.strip()
if choice=="a":
    name_input=input("hello what is your name i will add this to my data to learn and help further students with your data")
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
    name_data=input("what is your name")
    sleep_data=int(input(f"hello {name_data} how many hours do you sleep every day of the week on average this data will not be used to train and predict future users please only use numbers no letters"))
    print(name_data,sleep_data)
else:
    print("sorry that is not an option please choose either a or b")
