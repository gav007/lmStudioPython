import datetime

def get_time():
    return datetime.datetime.now().strftime("%H:%M")

def get_date():
    return datetime.datetime.today().strftime("%d-%m-%y")

tools = {
    "get_time": {"about":"This gets the current time",
                 "run": get_time},
    "get_date": {"about":"This gets the current date",
                     "run": get_date}
}