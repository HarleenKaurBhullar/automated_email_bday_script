import smtplib
from email.message import EmailMessage
import pandas as pd
import datetime
from datetime import datetime
import os
from dotenv import load_dotenv
load_dotenv()
password=os.getenv("password")
if not password:
    print("Password key not found!")
today=datetime.now().date()

def has_already_wished(to_id):
    try:
        wishdf=pd.read_csv("log_file.csv")
    except FileNotFoundError:
        return 0
    for _,row in wishdf.iterrows():
        logged_date = datetime.strptime(row["date"], "%Y-%m-%d").date()
        if(row["email"]==to_id and logged_date==today):

            print("already wished")
            return 1
        
    return 0

def new_log_entry(to_id):
    new_entry=pd.DataFrame([{'email':to_id,"date":today}])
    header= not os.path.exists("log_file.csv")
    new_entry.to_csv('log_file.csv',mode='a',header=header,index=False)
    print("logged to file")

from_addr=os.getenv("email")

def sendwishes(to_id,name):
    msg=EmailMessage()
    msg["Subject"]="Test via email"
    msg["From"]=from_addr
    msg["To"]=to_id
    msg.set_content(f"happy birthday {name}")

    server=smtplib.SMTP("smtp.gmail.com",587)
    server.starttls()
    server.login(from_addr,password)
    server.send_message(msg)
    server.quit()

def main():
    df1=pd.read_csv("birthdays.csv")
    for _,row in df1.iterrows():
        birthday = datetime.strptime(row["date"], "%Y-%m-%d").date()
        if birthday.month == today.month and birthday.day == today.day:
            if(not has_already_wished(row["email"])):
                new_log_entry(row["email"])
                try:
                    sendwishes(row["email"],row["name"])
                except:
                    print("Network issue")


if __name__=="__main__":
    main()



