from flask import Blueprint, render_template, url_for, request, session, flash, redirect
from .models import Tattooist, Design, Order
from datetime import datetime
from .forms import CheckoutForm
from . import db


bp = Blueprint('main', __name__)


@bp.route('/')
def index():
    #nav
    tattooists = Tattooist.query.all()
    #best Seller
    designs = Design.query.all()
    return render_template('index.html',designs = designs, tattooists = tattooists)

@bp.route('/Designs/<int:tattooistid>/')
def tattooistdesigns(tattooistid):  #tattooist id is passed by url
    #nav
    tattooists = Tattooist.query.order_by(Tattooist.name).all()
    #tattoist info
    artist = Tattooist.query.get(tattooistid)
    print(artist)

    #designs list
    tattooistdesigns = Design.query.filter(Design.tattooist_id == tattooistid).all()
    return render_template('tattooistdesigns.html', designs = tattooistdesigns, tattooist = artist , tattooists = tattooists)


@bp.route('/alldesigns/')
def alldesigns():
    #nav
    tattooists = Tattooist.query.order_by(Tattooist.name).all()
    #designs list
    designs = Design.query.all()
    return render_template('tattooistdesigns.html', designs = designs, tattooists = tattooists)

@bp.route('/designs/')
def search():
    #get the form value
    search = request.args.get('search')
    print(search)
    # substrings will match
    search = '%{}%'.format(search)
     #nav
    tattooists = Tattooist.query.order_by(Tattooist.name).all()
    #designs list
    tattooistdesigns = Design.query.filter(Design.description.like(search)).all()
    return render_template('tattooistdesigns.html', designs=tattooistdesigns, tattooists = tattooists)

#detail page
@bp.route('/detail/<int:designid>/')
def detail(designid):
    #get the value
    design_id = request.values.get('design_id')
    #you may also like section
    designs = Design.query.all()
     #nav
    tattooists = Tattooist.query.order_by(Tattooist.name).all()
    #designs list
    design = Design.query.get(designid)
    tattooist = Tattooist.query.get(design.tattooist_id)
    print(design)
    return render_template('detail.html', design=design, tattooist = tattooist, tattooists = tattooists, designs = designs)


# Referred to as "Cart" to the user
@bp.route('/order', methods=['POST','GET'])
def order():
    design_id = request.values.get('design_id')
    #nav
    tattooists = Tattooist.query.order_by(Tattooist.name).all()

    # retrieve order if there is one
    if 'order_id'in session.keys():
        order = Order.query.get(session['order_id'])
        # order will be None if order_id stale
    else:
        # there is no order
        order = None

    # create new order if needed
    if order is None:
        order = Order(status = False, first_name='', surname='', email='', phone='', total_cost=0, date=datetime.now())
        try:
            db.session.add(order)
            db.session.commit()
            session['order_id'] = order.id
        except:
            print('failed at creating a new order')
            order = None
    
    # calcultate totalprice
    total_price = 0
    if order is not None:
        for design in order.designs:
            total_price = total_price + design.price
    
    # are we adding an item?
    if design_id is not None and order is not None:
        design = Design.query.get(design_id)
        if design not in order.designs:
            try:
                order.designs.append(design)
                db.session.commit()
            except:
                return 'There was an issue adding the item to your basket'
            return redirect(url_for('main.order'))
        else:
            flash('item already in basket')
            return redirect(url_for('main.order'))
    return render_template('order.html', order = order, total_price=total_price,tattooists = tattooists)

# Delete specific cart items
@bp.route('/deleteorderitem', methods=['POST'])
def deleteorderitem():
    id=request.form['id']
    if 'order_id' in session:
        order = Order.query.get_or_404(session['order_id'])
        design_to_delete = Design.query.get(id)
        try:
            order.designs.remove(design_to_delete)
            db.session.commit()
            return redirect(url_for('main.order'))
        except:
            return 'Problem deleting item from order'
    return redirect(url_for('main.order'))

# Scrap cart
@bp.route('/deleteorder')
def deleteorder():
    if 'order_id' in session:
        del session['order_id']
        flash('All items deleted')
    return redirect(url_for('main.index'))

@bp.route('/checkout', methods=['POST','GET'])
def checkout():
    #nav
    tattooists = Tattooist.query.all()

    form = CheckoutForm() 
    if 'order_id' in session:
        order = Order.query.get_or_404(session['order_id'])
       
        if form.validate_on_submit():
            order.status = True
            order.first_name = form.first_name.data
            order.surname = form.surname.data
            order.email = form.email.data
            order.phone = form.phone.data
            totalcost = 0
            for design in order.designs:
                totalcost = totalcost + design.price
            order.totalcost = totalcost
            order.date = datetime.now()
            try:
                db.session.commit()
                del session['order_id']
                flash('Thank you! One of our awesome team members will contact you soon...')
                return redirect(url_for('main.index'))
            except:
                return 'There was an issue completing your order'
    return render_template('checkout.html', form = form, tattooists = tattooists)




