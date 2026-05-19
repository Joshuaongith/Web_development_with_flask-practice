from flask import Flask

# decorators

def make_bold(func):
    def wrapper():
        return f"<b>{func()}</b>"
    return wrapper

def make_underline(func):
    def wrapper():
        return f"<u>{func()}</u>"
    return wrapper

def make_emphasis(func):
    def wrapper():
        return f"<em>{func()}</em>"
    return wrapper
app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<h1 style='text-align: center'>Hello, World!</h1>"\
           "<p>This is a paragraph.</p>"\
           "<img src='https://media4.giphy.com/media/v1.Y2lkPTc5MGI3NjExOWJrNTkxeG9iOTN4MXV1MWx5YzdsaWY4N3loODQyeGg5NW45dWVsciZlcD12MV9naWZzX3NlYXJjaCZjdD1n/4jFw2LIFdYPADoqApx/giphy.webp' width=400>"

@app.route("/bye")
@make_bold
@make_underline
@make_emphasis
def say_bye():
    return "<h1>Bye</h1>"
@app.route("/<name>/<int:number>")
def greeting(name, number):
    return f"<h1>Hello, {name}! you are {number} years old!</h1>"


if __name__ == "__main__":
    app.run(debug=True)

