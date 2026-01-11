import os

from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session,url_for
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash


from helpers import apology, login_required, lookup, usd

# Configure application
app = Flask(__name__)

# Custom filter
app.jinja_env.filters["usd"] = usd

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///najia.db")

#configuring
app.config["TEMPLATES_AUTO_RELOAD"] = True


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
@login_required
def index():
    """Show products"""
    # Get user information
    user_id = session["user_id"]
    products = db.execute("SELECT * FROM products")
    if not products:
        return apology("no products to show",200)

    return render_template("index.html",products=products)




@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""

    # Forget any user_id
    session.clear()

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # Ensure username was submitted
        if not request.form.get("username"):
            return apology("must provide username", 400)

        # Ensure password was submitted
        elif not request.form.get("password"):
            return apology("must provide password", 400)

        # Query database for username
        rows = db.execute(
            "SELECT * FROM users WHERE username = ?", request.form.get("username")
        )

        # Ensure username exists and password is correct
        if len(rows) != 1 or not check_password_hash(
            rows[0]["hash"], request.form.get("password")
        ):
            return apology("invalid username and/or password", 401)

        # Remember which user has logged in
        session["user_id"] = rows[0]["id"]

        # Redirect user to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("login.html")


@app.route("/logout")
def logout():
    """Log user out"""

    # Forget any user_id
    session.clear()

    # Redirect user to login form
    return redirect("/")



@app.route("/register", methods=["GET", "POST"])
def register():
    """Register user"""
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")
        if not username or not password or not confirmation:
            return apology("All feilds must be filled", 400)
        # Query database for username
        rows = db.execute("SELECT * FROM users WHERE username = ?", username)
        # Ensure username exists and password is correct
        if len(rows) > 0:
            return apology("username is already exist!", 409)
        if password != confirmation:
            return apology("passwords do not match", 400)

        hashed = generate_password_hash(password)
        db.execute("INSERT INTO users (username,hash) VALUES(?,?)", username, hashed)
        return redirect("/login")
    return render_template("register.html")


@app.route("/products")
@login_required
def products():
    """Show products"""
    # Get user information
    user_id = session["user_id"]
    products = db.execute("SELECT * FROM products;")
    if not products:
        return apology("no products to show",200)

    return render_template("index.html",products=products)

@app.route("/addfav")
@login_required
def addfav():
    """add products"""
    # Get user information
    user_id = session["user_id"]
    product_id=request.args.get('product_id')
    db.execute("INSERT INTO favorite (user_id,product_id) VALUES(?,?)",user_id,product_id)
    return redirect("/")

@app.route("/addcart")
@login_required
def addcart():
    """add products"""
    # Get user information
    user_id = session["user_id"]
    product_id=request.args.get('product_id')
    db.execute("INSERT INTO cart (user_id,product_id) VALUES(?,?)",user_id,product_id)
    return redirect("/")

@app.route("/addcartInfav")
@login_required
def addcartInfav():
    """add products"""
    # Get user information
    user_id = session["user_id"]
    product_id=request.args.get('product_id')
    db.execute("INSERT INTO cart (user_id,product_id) VALUES(?,?)",user_id,product_id)
    return redirect("/favorite")

@app.route("/favorite")
@login_required
def fav():
    """show products"""
    # Get user information
    user_id = session["user_id"]

    products=db.execute(
        "SELECT * FROM favorite JOIN products ON favorite.product_id=products.id WHERE favorite.user_id=?",user_id)
    return render_template("favorite.html",products=products)

@app.route("/cart")
@login_required
def cart():
    """show products"""
    # Get user information
    user_id = session["user_id"]
    total=db.execute("select sum(price) from products join cart on cart.product_id=products.id where cart.user_id=?",user_id)
    total = total[0]['sum(price)']
    products=db.execute(
        "SELECT * FROM cart JOIN products ON cart.product_id=products.id WHERE cart.user_id=?",user_id)
    return render_template("cart.html",products=products,total=total)

@app.route("/purchase",methods=["POST"])
@login_required
def purchase():
    """show products"""
    # Get user information
    user_id = session["user_id"]
    total=db.execute("select sum(price) from products join cart on cart.product_id=products.id where cart.user_id=?",user_id)
    total = total[0]['sum(price)']


    order_id = db.execute("insert into orders (user_id, total_price) values (?, ?)", user_id, total)

    products_ids=db.execute("select product_id from cart where user_id=?",user_id)
    for pid in products_ids:
       db.execute("INSERT INTO order_items (order_id, product_id) VALUES (?, ?) ON CONFLICT (order_id, product_id) DO NOTHING;",order_id,pid['product_id'])


    db.execute("delete from cart where user_id=?",user_id)
    return redirect(url_for("orders", query=order_id))


@app.route("/orders")
@login_required
def orders():
    """show products"""
    # Get user information
    user_id = session["user_id"]
    orders=db.execute("SELECT * FROM order_items JOIN orders ON order_items.order_id=orders.id JOIN products ON products.id=order_items.product_id WHERE orders.user_id=?",user_id)
    #restructure orders to include products list
    restructured_orders = []
    for order in orders:
        product_info = {
            "name": order["name"],
            "price": order["price"],
            "picture_path": order["picture_path"]
        }
        del order["name"], order["price"], order["picture_path"]  # Remove redundant fields
        order["products"] = [product_info]  # Create the products list
        restructured_orders.append(order)
    return render_template("orders.html",orders=orders)
