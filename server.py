from flask import Flask,render_template

app = Flask(__name__)

@app.route('/')
def index():
    title = 'Home Page'
    return render_template('index.html', title=title)

@app.route('/about')
def about():
    title = 'About Page'
    name = 'Sitthinon Kongton'
    email = 'std.67122420321@ubru.ac.th'
    mobile = '06225125860'
    age = 21
    return render_template('about.html',title=title, name=name, email=email, mobile=mobile, age=age)

@app.route('/favorite/foods')
def favorite_foods():
    title = 'Favorite Foods page'
    foods = ['กระเพราหมูสับไข่ดาว', 'ส้มตำ', 'ลาบเป็ด', 'ต้มไก่บ้าน', ]
    return render_template('favorite_foods.html',
                           title=title,
                           foods=foods)

@app.route('/favorite/sports')
def favorite_sports():
    title = 'Favorite Sports page'
    sports = ['ฟุตบอล', 'ฟุตซอล', 'บาสเกตบอล', 'วอลเลย์บอล', 'แบดมินตัน','เซปักตะกร้อ']
    return render_template('favorite_sports.html',
                           title=title,
                           sports=sports)