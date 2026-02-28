import os
AWS_REGION = os.getenv("AWS_REGION", "us-east-1")
MOVIES_TABLE = os.getenv("MOVIES_TABLE", "Movies")
BOOKINGS_TABLE = os.getenv("BOOKINGS_TABLE", "Bookings")
S3_BUCKET = os.getenv("S3_BUCKET", "movie-magic-assets")
COGNITO_USER_POOL_ID = os.getenv("COGNITO_USER_POOL_ID", "")
COGNITO_CLIENT_ID = os.getenv("COGNITO_CLIENT_ID", "")