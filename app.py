from flask import Flask, render_template, request, redirect, url_for
import aws_utils

app = Flask(__name__)

# Home Page
@app.route('/')
def index():
    movies = aws_utils.get_movies()
    return render_template('index.html', movies=movies)

# Movie Details & Booking Page
@app.route('/movies/<movie_id>')
def movie_details(movie_id):
    movie = aws_utils.get_movie_by_id(movie_id)
    return render_template('movies.html', movie=movie)

# Booking Form
@app.route('/book/<movie_id>', methods=['GET', 'POST'])
def book_ticket(movie_id):
    movie = aws_utils.get_movie_by_id(movie_id)
    if request.method == 'POST':
        name = request.form['name']
        seats = request.form['seats']
        booking_id = aws_utils.save_booking(movie_id, name, seats)
        return redirect(url_for('confirmation', booking_id=booking_id))
    return render_template('booking.html', movie=movie)

# Confirmation Page
@app.route('/confirmation/<booking_id>')
def confirmation(booking_id):
    booking = aws_utils.get_booking(booking_id)
    return render_template('confirmation.html', booking=booking)

if __name__ == '__main__':
    app.run(debug=True)
