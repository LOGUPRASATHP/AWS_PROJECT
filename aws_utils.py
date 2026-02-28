import boto3
import uuid

# DynamoDB client
dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
movies_table = dynamodb.Table('Movies')
bookings_table = dynamodb.Table('Bookings')

def get_movies():
    response = movies_table.scan()
    return response['Items']

def get_movie_by_id(movie_id):
    response = movies_table.get_item(Key={'movie_id': movie_id})
    return response['Item']

def save_booking(movie_id, name, seats):
    booking_id = str(uuid.uuid4())
    bookings_table.put_item(
        Item={
            'booking_id': booking_id,
            'movie_id': movie_id,
            'name': name,
            'seats': seats
        }
    )
    return booking_id

def get_booking(booking_id):
    response = bookings_table.get_item(Key={'booking_id': booking_id})
    return response['Item']
