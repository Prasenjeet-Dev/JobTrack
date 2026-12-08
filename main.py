from pydantic import BaseModel #validate and structure the data
from fastapi import FastAPI #handles api request and responses
app = FastAPI() # uses fastapi and its functions
applications = [] #creates list  

class JobApplication(BaseModel): #blueprint
    company: str
    role: str
    status: str = "Applied"

@app.get("/") # we will get this message at home page of server
def home():
    return {"message": "Jobtrack is running"}

@app.post("/applications") #used for posting datalils and status
def create_application(job: JobApplication):
    applications.append(job)
    return job  

@app.get("/application")
def get_application():
    return applications