from flask import Blueprint
from . import db
from .models import Tattooist, Design
import datetime

bp = Blueprint('admin', __name__, url_prefix='/admin')

# function to put some seed data in the database
@bp.route('/dbseed')
def dbseed():
    gyuri = Tattooist(name = 'GyuriPark', career = '7years experience', image = 'top4.jpg')
    jenny = Tattooist(name = 'JennyLee', career = '5years experience', image = 'top5.jpg')
    mandy = Tattooist(name = 'MandyKim', career = '2years experience', image = 'top3.jpg')
    june = Tattooist(name = 'JuneChoi', career = '3years experience', image = 'top4.jpg')
      
    try:
        db.session.add(gyuri)
        db.session.add(jenny)
        db.session.add(mandy)
        db.session.add(june)
        db.session.commit()
    except:
        return 'There was an issue adding the cities in dbseed function'

    design1 = Design(name = 'Angel', price =  25.30, size = '200mm * 400mm', availability = True, description = '''Looking for a romantic and stylish way to show you’re a lover at heart?
    Look no further than this rose tattoo with the word "love" incorporated into the design.
    Featuring a stunning rose and the word "love" in elegant script, this tattoo is perfect for expressing your feelings in a unique and eye-catching way.

    Whether you're looking to surprise your special someone with a romantic gesture, or just want to express your own love for life, our love rose tattoo is the perfect choice. So why wait? Order yours today and show the world what's in your heart!''', image = 'top5.jpg', tattooist_id = 1)

    design2 = Design(name = 'Good Vibes', price =  23.90, size = '200mm * 800mm', availability = True, description = '''Looking for a romantic and stylish way to show you’re a lover at heart?
    Look no further than this rose tattoo with the word "love" incorporated into the design.
    Featuring a stunning rose and the word "love" in elegant script, this tattoo is perfect for expressing your feelings in a unique and eye-catching way.

    Whether you're looking to surprise your special someone with a romantic gesture, or just want to express your own love for life, our love rose tattoo is the perfect choice. So why wait? Order yours today and show the world what's in your heart!''', image = '6.jpg', tattooist_id = 1)
    design3 = Design(name = 'Crown', price =  50.70, size = '200mm * 800mm', availability = True, description = '''Looking for a romantic and stylish way to show you’re a lover at heart?
    Look no further than this rose tattoo with the word "love" incorporated into the design.
    Featuring a stunning rose and the word "love" in elegant script, this tattoo is perfect for expressing your feelings in a unique and eye-catching way.

    Whether you're looking to surprise your special someone with a romantic gesture, or just want to express your own love for life, our love rose tattoo is the perfect choice. So why wait? Order yours today and show the world what's in your heart!''', image = '7.jpg', tattooist_id = 1)
    design4 = Design(name = 'Little Wave', price =  43.90, size = '200mm * 800mm', availability = True, description = '''Looking for a romantic and stylish way to show you’re a lover at heart?
    Look no further than this rose tattoo with the word "love" incorporated into the design.
    Featuring a stunning rose and the word "love" in elegant script, this tattoo is perfect for expressing your feelings in a unique and eye-catching way.

    Whether you're looking to surprise your special someone with a romantic gesture, or just want to express your own love for life, our love rose tattoo is the perfect choice. So why wait? Order yours today and show the world what's in your heart!''', image = '8.jpg', tattooist_id = 1)
    design5 = Design(name = 'Warrior', price =  38.90, size = '200mm * 800mm', availability = True, description = '''Looking for a romantic and stylish way to show you’re a lover at heart?
    Look no further than this rose tattoo with the word "love" incorporated into the design.
    Featuring a stunning rose and the word "love" in elegant script, this tattoo is perfect for expressing your feelings in a unique and eye-catching way.

    Whether you're looking to surprise your special someone with a romantic gesture, or just want to express your own love for life, our love rose tattoo is the perfect choice. So why wait? Order yours today and show the world what's in your heart!''', image = '9.jpg', tattooist_id = 1)
    design6 = Design(name = 'Moon', price =  13.90, size = '200mm * 800mm', availability = True, description = '''Looking for a romantic and stylish way to show you’re a lover at heart?
    Look no further than this rose tattoo with the word "love" incorporated into the design.
    Featuring a stunning rose and the word "love" in elegant script, this tattoo is perfect for expressing your feelings in a unique and eye-catching way.

    Whether you're looking to surprise your special someone with a romantic gesture, or just want to express your own love for life, our love rose tattoo is the perfect choice. So why wait? Order yours today and show the world what's in your heart!''', image = '10.jpg', tattooist_id = 1)
    design7 = Design(name = 'Power', price =  24.90, size = '200mm * 800mm', availability = True, description = '''Looking for a romantic and stylish way to show you’re a lover at heart?
    Look no further than this rose tattoo with the word "love" incorporated into the design.
    Featuring a stunning rose and the word "love" in elegant script, this tattoo is perfect for expressing your feelings in a unique and eye-catching way.

    Whether you're looking to surprise your special someone with a romantic gesture, or just want to express your own love for life, our love rose tattoo is the perfect choice. So why wait? Order yours today and show the world what's in your heart!''', image = '11.jpg', tattooist_id = 1)

    design8 = Design(name = 'Tiger N0.8', price =  20.90, size = '700mm * 100mm', availability = False, description = '''Looking for a romantic and stylish way to show you’re a lover at heart?
    Look no further than this rose tattoo with the word "love" incorporated into the design.
    Featuring a stunning rose and the word "love" in elegant script, this tattoo is perfect for expressing your feelings in a unique and eye-catching way.

    Whether you're looking to surprise your special someone with a romantic gesture, or just want to express your own love for life, our love rose tattoo is the perfect choice. So why wait? Order yours today and show the world what's in your heart!''', image = '12.jpg', tattooist_id = 2)
    design9 = Design(name = 'Floral Butterfly', price =  30.32, size = '700mm * 100mm', availability = False, description = '''Looking for a romantic and stylish way to show you’re a lover at heart?
    Look no further than this rose tattoo with the word "love" incorporated into the design.
    Featuring a stunning rose and the word "love" in elegant script, this tattoo is perfect for expressing your feelings in a unique and eye-catching way.

    Whether you're looking to surprise your special someone with a romantic gesture, or just want to express your own love for life, our love rose tattoo is the perfect choice. So why wait? Order yours today and show the world what's in your heart!''', image = '13.jpg', tattooist_id = 2)
    design10 = Design(name = 'Lion', price =  77.90, size = '700mm * 100mm', availability = False, description = '''Looking for a romantic and stylish way to show you’re a lover at heart?
    Look no further than this rose tattoo with the word "love" incorporated into the design.
    Featuring a stunning rose and the word "love" in elegant script, this tattoo is perfect for expressing your feelings in a unique and eye-catching way.

    Whether you're looking to surprise your special someone with a romantic gesture, or just want to express your own love for life, our love rose tattoo is the perfect choice. So why wait? Order yours today and show the world what's in your heart!''', image = '14.jpg', tattooist_id = 2)
    design11 = Design(name = 'Elements', price =  11.90, size = '700mm * 100mm', availability = False, description = '''Looking for a romantic and stylish way to show you’re a lover at heart?
    Look no further than this rose tattoo with the word "love" incorporated into the design.
    Featuring a stunning rose and the word "love" in elegant script, this tattoo is perfect for expressing your feelings in a unique and eye-catching way.

    Whether you're looking to surprise your special someone with a romantic gesture, or just want to express your own love for life, our love rose tattoo is the perfect choice. So why wait? Order yours today and show the world what's in your heart!''', image = '15.jpg', tattooist_id = 2)
    design12 = Design(name = 'Palm Tree', price =  24.80, size = '700mm * 100mm', availability = False, description = '''Looking for a romantic and stylish way to show you’re a lover at heart?
    Look no further than this rose tattoo with the word "love" incorporated into the design.
    Featuring a stunning rose and the word "love" in elegant script, this tattoo is perfect for expressing your feelings in a unique and eye-catching way.

    Whether you're looking to surprise your special someone with a romantic gesture, or just want to express your own love for life, our love rose tattoo is the perfect choice. So why wait? Order yours today and show the world what's in your heart!''', image = '16.jpg', tattooist_id = 2)
    design13 = Design(name = 'World Map', price =  9.00, size = '700mm * 100mm', availability = False, description = '''Looking for a romantic and stylish way to show you’re a lover at heart?
    Look no further than this rose tattoo with the word "love" incorporated into the design.
    Featuring a stunning rose and the word "love" in elegant script, this tattoo is perfect for expressing your feelings in a unique and eye-catching way.

    Whether you're looking to surprise your special someone with a romantic gesture, or just want to express your own love for life, our love rose tattoo is the perfect choice. So why wait? Order yours today and show the world what's in your heart!''', image = '17.jpg', tattooist_id = 2)
    design14 = Design(name = 'Heart', price =  37.90, size = '700mm * 100mm', availability = False, description = '''Looking for a romantic and stylish way to show you’re a lover at heart?
    Look no further than this rose tattoo with the word "love" incorporated into the design.
    Featuring a stunning rose and the word "love" in elegant script, this tattoo is perfect for expressing your feelings in a unique and eye-catching way.

    Whether you're looking to surprise your special someone with a romantic gesture, or just want to express your own love for life, our love rose tattoo is the perfect choice. So why wait? Order yours today and show the world what's in your heart!''', image = '18.jpg', tattooist_id = 2)

    design15 = Design(name = 'Sky', price =  17.28, size = '700mm * 100mm', availability = False, description = '''Looking for a romantic and stylish way to show you’re a lover at heart?
    Look no further than this rose tattoo with the word "love" incorporated into the design.
    Featuring a stunning rose and the word "love" in elegant script, this tattoo is perfect for expressing your feelings in a unique and eye-catching way.

    Whether you're looking to surprise your special someone with a romantic gesture, or just want to express your own love for life, our love rose tattoo is the perfect choice. So why wait? Order yours today and show the world what's in your heart!''', image = '19.jpg', tattooist_id = 3)
    design16 = Design(name = 'Palette', price =  41.99, size = '700mm * 100mm', availability = False, description = '''Looking for a romantic and stylish way to show you’re a lover at heart?
    Look no further than this rose tattoo with the word "love" incorporated into the design.
    Featuring a stunning rose and the word "love" in elegant script, this tattoo is perfect for expressing your feelings in a unique and eye-catching way.

    Whether you're looking to surprise your special someone with a romantic gesture, or just want to express your own love for life, our love rose tattoo is the perfect choice. So why wait? Order yours today and show the world what's in your heart!''', image = '19.jpg', tattooist_id = 4)

    
    try:
        db.session.add(design1)
        db.session.add(design2)
        db.session.add(design3)
        db.session.add(design4)
        db.session.add(design5)
        db.session.add(design6)
        db.session.add(design7)
        db.session.add(design8)
        db.session.add(design9)
        db.session.add(design10)
        db.session.add(design11)
        db.session.add(design12)
        db.session.add(design13)
        db.session.add(design14)
        db.session.add(design15)
        db.session.add(design16)
        db.session.commit()
    except:
        return 'There was an issue adding a tour in dbseed function'

    return 'DATA LOADED'