#!/bin/python

'''
File that initializes application. 
'''
import os

import flask

def create_app(test_config=None): 
    # This is to create and configure the app
    app = flask.Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
                SECRET_KEY='dev',
                DATABASE=os.path.join(app.instance_path, 'app.sqlite')
                )

    if test_config is None:
        # This is to load the instance config file when testing, so long as it exists
        app.config.from_pyfile('config.py', silent=True)
    else:
        # This will load the test config if it is passed in instead of the instance config
        app.config.from_mapping(test_config)

    os.makedirs(app.instance_path, exist_ok=True)

    # Flask says that the following is supposed to produce a page that says Hello

    @app.route('/')
    def hello():
        return 'Hello, World!'

    return app
