#!/bin/python

'''
This is the file responsible for creating all the directories
that the web application will need to properly interact
'''

from flask import Blueprint, render_template
# Modules will be added as the web app progresses

routes = Blueprint('routes', __name__)

@routes.route('/') # root; this is the 'home base' route
def hello():
    #print('function returned') # This print statement help me see that Flask automatically calls the hello()
                                # function when the URL '/' is visited in the browser. No need to manually call hello()
    return render_template('base.html')
