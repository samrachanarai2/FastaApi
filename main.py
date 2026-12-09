from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return{"message": "Hello ,World!"}

@app.get("/about")
def about():
    return{"message":"I am Samrachana Rai"}

@app.get("/student")
def Student():
    return{
        "message": "I am student", 
        "Name": "Samrachana rai ",
        " Age ":"18" ,
           }