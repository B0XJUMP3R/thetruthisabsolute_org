#!/bin/python


from flask import Flask

'''
This is the main file to execute the app. In development for now (meaning it
missing a ton of stuff it needs to run correctly.)
'''

app = Flask(__name__)

from app.routes import create_app # import create_app method to with print statement for troubleshooting

create_app()

if __name__=='__main__':
    app.run(debug=True)

