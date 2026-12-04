import csv
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

#Create a FastAPI object to handle incoming requests
app = FastAPI()

#When a request is made to home page (/) ,call a function that returns HTML to the browser
@app.get("/", response_class=HTMLResponse)
def home() -> str:#when / page is requested call this function
    return "<h1>Welcome to the UFO sightings API</h1>"

#function to read the csv file and return a list of dictionaries
def load_ufo_data(file_path: str)->list[dict]:
    sightings = []

    with open(file_path, mode ='r',encoding='utf-8') as file:
        csv_reader = csv.DictReader(file)
        for row in csv_reader:
            sightings.append(row)
    
    return sightings

#new route to display ALL the sightings if no query parameter for country was provided, otherwise only for that country
@app.get("/ufo_sightings")
def get_sightings(country:str ="") ->list[dict]:
    
    sightings = load_ufo_data('data/sightings.csv')
    country = country.strip().lower()
    
    if country:
       #return matching rows
       #loop through rows, if country of the row matches country, append to a new list. then return the new list
        sightings = [sighting for sighting in sightings if sighting['country'].strip().lower() == country]
            
    return sightings
   
#FastAPI will cast the list of dictionaries as JSON

# CHANGE the ufo_sightings route to work when a country and a state are provided as route parameters
#This means it should work if no query param, only country, or both country and state are provided
# Use & between query parameters in the URL ->http://127.0.0.1:8000/ufo_sightings?country=ca&state=ab