#!/bin/python 

import flask, render_template


@app.route('/')
    def index():
        return render template('home.html)
