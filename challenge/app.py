# app.py

from flask import Flask
import redis

app = Flask(__name__)
r = redis.Redis(host='redis', port=6379)

@app.route('/')
def welcome():
    return 'Welcome!'

@app.route('/count')
def count_visit():
    # Increment the visit count
    visit_count = r.incr('visit_count')
    return f'This page has been visited {visit_count} times.'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)