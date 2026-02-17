#import flask - from the package import a module
from flask import Flask, render_template
from flask_bootstrap import Bootstrap4
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

#create a function that creates a web application
# a web server will run this web application
def create_app():
    app = Flask(__name__)  # this is the name of the module/package that is calling this app
    app.debug = True

    #secret key so we can use session
    app.secret_key = 'BetterSecretNeeded123'

    #Set the app configuration data
    app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///alltatt.sqlite'

    #initialize db with flask app
    db.init_app(app)

    bootstrap = Bootstrap4(app)

    #add the Blueprint
    from . import views
    app.register_blueprint(views.bp)
    # from . import admin
    # app.register_blueprint(admin.bp) 
    
    @app.errorhandler(404) 
    # inbuilt function which takes error as parameter 
    def not_found(e): 
      return render_template("404.html")

    @app.errorhandler(500) 
    # inbuilt function which takes error as parameter 
    def internal_error(e): 
      return render_template("500.html")

    return app




    