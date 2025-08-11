from flask import Flask, render_template

app = Flask(__name__)

# Homepage route
@app.route('/')
def home():
    return render_template('homepage.html')

# Boxing events page route
@app.route('/boxing_events')  # No .html in the route
def boxing_events():
    return render_template('boxing_events.html')

if __name__ == '__main__':
    app.run(debug=True)
