from datetime import datetime
from . import db

class Tattooist(db.Model):
    __tablename__ = 'tattooists'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), unique=True)
    career = db.Column(db.String(500), nullable=False)
    image = db.Column(db.String(60), nullable=False, default = 'default.jpeg')
    designs = db.relationship('Design', backref='Tattooist', cascade="all, delete-orphan")

    def __repr__(self):
        return f"ID: {self.id}\nName: {self.name}\nCareer: {self.career}\n"
    
orderdetails = db.Table('orderdetails', 
    db.Column('order_id', db.Integer,db.ForeignKey('orders.id'), nullable=False),
    db.Column('design_id',db.Integer,db.ForeignKey('designs.id'),nullable=False),
    db.PrimaryKeyConstraint('order_id', 'design_id') )

class Design(db.Model):
    __tablename__ = 'designs'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64),nullable=False)
    price = db.Column(db.Float, nullable=False)
    size = db.Column(db.String(60),nullable=False)
    availability = db.Column(db.Boolean, default=True)
    description = db.Column(db.String(500), nullable=False)
    image = db.Column(db.String(60), nullable=False)
    tattooist_id = db.Column(db.Integer, db.ForeignKey('tattooists.id'))
    
    def __repr__(self):
        return f"ID: {self.id}\nName: {self.name}\nprice: {self.price}\nsize: {self.size}\navailability: {self.availability}\ndescription: {self.description}\nImage: {self.image}\ntattooist: {self.tattooist_id}\n"

class Order(db.Model):
    __tablename__ = 'orders'
    id = db.Column(db.Integer, primary_key=True)
    status = db.Column(db.Boolean, default=False)
    first_name = db.Column(db.String(64))
    surname = db.Column(db.String(64))
    email = db.Column(db.String(128))
    phone = db.Column(db.String(32))
    total_cost = db.Column(db.Float)
    date = db.Column(db.DateTime)
    designs = db.relationship("Design", secondary=orderdetails, backref="orders")
    
    def __repr__(self):
        return f"ID: {self.id}\nStatus: {self.status}\nFirst Name: {self.first_name}\nSurname: {self.surname}\nEmail: {self.email}\nPhone: {self.phone}\nDate: {self.date}\nDesigns: {self.designs}\nTotal Cost: ${self.total_cost}\n"

# class Tattooist:
#     def __init__(self, id, name, career, image):
#         self.id = id
#         self.name = name
#         self.career = career
#         self.image = image

#     def get_tattooist_details(self):
#         return str(self)
    
#     def __repr__(self):
#         str = "Name: {}, Career: {}, Image: {} \n"
#         str = str.format(self.name, self.career, self.image)
#         return str
    
# class Design:
#     def __init__(self, id, name, price, size, tattooist, availability, description, image):
#         self.id = id
#         self.name = name
#         self.price = price
#         self.size = size
#         self.tattooist = tattooist
#         self.availability = availability
#         self.description = description
#         self.image = image

#     def get_tattoo_design_details(self):
#         return str(self)
    
#     def __repr__(self):
#         str = "Name: {}, Price: {}, Size: {}, Tattooist: {}, Availability: {}, Description: {}, Image: {}  \n"
#         str = str.format(self.name, self.price, self.size,self.tattooist, self.availability, self.description, self.image)
#         return str
    
# class Order:
#     def __init__(self, id, status, firstname, surname, email, phone, date, designs, total_cost ):
#         self.id = id
#         self.status = status
#         self.firstname = firstname
#         self.surname = surname
#         self.email = email
#         self.phone = phone
#         self.date = date
#         self.designs = designs
#         self.total_cost = total_cost

#     def get_order_details(self):
#         return str(self)
    
#     def __repr__(self):
#         str = "Status: {}, Firstname: {}, Surname: {}, Email: {}, Phone: {}, Date: {}, Designs: {}, Total Cost: {}  \n"
#         str = str.format(self.status, self.firstname, self.surname,self.email, self.phone, self.date, self.designs, self.total_cost)
#         return str