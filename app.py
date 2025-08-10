from flask import Flask

app = Flask(__name__)


@app.route('/')
def hello_world():  # put application's code here
    return 'Hello World :)'


@app.route('/greet')
@app.route('/greet/<name>')
def greet(name="Ronald Kelly"):
    return f"Hello {name}"


@app.route('/f')
def pass_celsius_to_fahrenheit(celsius = 100.2):
    fahrenheit = convert_celsius_to_fahrenheit(celsius)
    return f"100.2 degrees celsius = {fahrenheit} fahrenheit"


# From prac_02
def convert_celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    fahrenheit = celsius * 9.0 / 5 + 32
    return fahrenheit


if __name__ == '__main__':
    app.run()
