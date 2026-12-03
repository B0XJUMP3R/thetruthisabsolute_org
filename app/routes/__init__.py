#!/bin/python

'''
This file will create the method needed in order to 
run the application in main.py
'''

from flask import Flask

def create_app(): # This is to configure the app for initialization
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'ORALE VATO'

    print('app_created')

    from .routes import routes
    
    return app
