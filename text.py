#importing flask
from flask import *

#initializing and creating aflask app
app = Flask(__name__)

#defininga simple route/endpiont
#the designeted rout in a web application that corresponts to functions
@app.route("/api/home")
# the web appication function
def home ():
    return jsonify ({"message":"welcome to home api"})



#defining a simple ruote or endpoint
@app.route("/api/products")
#defining corresponding web applicatinon function


#defininga simple route/endpiont
def products():
    return jsonify ({"message" : "welcome to the product api"})

#defining a simple route/endpiont
@app.route("/api/services")
#defining a simple route/endpionti/service")
def services ():
    return jsonify ({"message" : "welcome to services api"})






#run the pp
app.run (debug= True)