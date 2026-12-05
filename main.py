#!/bin/python


from flask import Flask, blueprints

'''
This is the main file to execute the app. In development for now (meaning it
missing a ton of stuff it needs to run correctly.)
'''

app = Flask(__name__)

from app.routes.routes import routes, hello # import routes variable to register to create a useable file organizational structure

app.register_blueprint(routes)



if __name__=='__main__':
    app.run(debug=True)

