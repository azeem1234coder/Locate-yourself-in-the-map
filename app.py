import requests 
from flask import Flask,render_template,request

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def details():
    data= None
    api_key ="118c5b202bc54af580cefe046515f452"

    if request.method == "POST":
         location = request.form.get("location")
         url = f"https://api.opencagedata.com/geocode/v1/json?q={location}&key={api_key}"

         response = requests.get(url).json()
         data={
              "latitude" : response["results"] [0] ["geometry"]["lat"],
              "longitude": response["results"] [0] ["geometry"]["lng"],
         }

   


    return render_template('index.html',data=data)























app.run( host="0.0.0.0", port=8080 , debug=True)