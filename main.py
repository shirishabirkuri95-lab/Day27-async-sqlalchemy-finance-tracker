import csv, time
from database import init_db, Session
from models import User, Category, Transaction
from sqlalchemy import func

def load_data():
    start=time.time()
    init_db()
    session=Session()
    # Users and Categories
    for i in range(1,101):
        session.merge(User(id=i, name=f"User{i}"))
    cats={}
    for idx,name in enumerate(["Food","Travel","Shopping","Salary","Bills","Health"],1):
        session.merge(Category(id=idx, name=name))
        cats[name]=idx
    session.commit()
    # Bulk insert 75000
    transactions=[]
    try:
        with open("transactions.csv") as f:
            reader=csv.DictReader(f)
            for row in reader:
                if float(row["amount"])<=0: continue
                transactions.append(Transaction(id=int(row["id"]), amount=float(row["amount"]), type=row["type"], date=row["date"], user_id=int(row["user_id"]), category_id=cats[row["category"]]))
    except FileNotFoundError:
        print("Run generate_data.py first"); return
    session.bulk_save_objects(transactions)
    session.commit()
    print(f"Inserted {len(transactions)} records in {time.time()-start:.2f}s")
    # Summary query using ORM
    total=session.query(func.sum(Transaction.amount)).scalar()
    count=session.query(func.count(Transaction.id)).scalar()
    print(f"Total Records: {count}, Total Amount: {total}")
    session.close()

if __name__=="__main__":
    load_data()
