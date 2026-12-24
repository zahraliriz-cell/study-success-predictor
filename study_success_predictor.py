import csv
dictionaryy=[]
with open ("aaaa.csv","w", newline="")as file:
    writer=csv.writer(file)
    writer.writerow(["name","sleep","score"])
    writer.writerow(["zahra","9","100"])
    writer.writerow(["lilly","","98"])
    writer.writerow(["rosie","4","87"])
    writer.writerow(["hawthorn","8","97"])
    writer.writerow(["avery","10",""])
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
