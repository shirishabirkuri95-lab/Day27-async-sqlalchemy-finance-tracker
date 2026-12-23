import csv, random, json, time
start=time.time()
with open("config.json") as f: config=json.load(f)
categories=["Food","Travel","Shopping","Salary","Bills","Health"]
types=["Income","Expense"]
with open("transactions.csv","w",newline="") as f:
    w=csv.writer(f)
    w.writerow(["id","amount","category","type","date","user_id"])
    for i in range(1, config["record_count"]+1):
        w.writerow([i, random.randint(100,50000), random.choice(categories), random.choice(types), "2026-12-01", random.randint(1,100)])
print(f"Generated {config['record_count']} records in {time.time()-start:.2f}s")
