#!/bin/python

'''
This is the file responsible for creating all the directories
that the web application will need to properly interact
'''

from flask import Blueprint, render_template
# Modules will be added as the web app progresses

views = Blueprint('views', __name__,
                  template_folder='templates')

@views.route('/') # root; this is the 'home base' route
def hello():
    return 'Hello, World!'
