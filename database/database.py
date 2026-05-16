import os
from dotenv import load_dotenv
from pymongo import MongoClient
from utils import *
import bcrypt

load_dotenv()
MONGO_URI = os.getenv("MONGO_URI")

try:
    client = MongoClient(MONGO_URI)
    db = client["app"]
    collection = db["users"]
    client.server_info()
    print("Connected to MongoDB!")
except:
    print("ERROR: Database connection failed!")

def hash_password(password):
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')

def verify_password(plain_password, hashed_password):
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))

def check_login(username, password):
    user = collection.find_one({"username" : username})

    if user:
        if verify_password(password, user["password"]):
            return True

    return False

def create_user(username, password):
    if collection.find_one({"username" : username}):
        return False

    hashed_password = hash_password(password)

    user_data = {"username" : username,
                 "password" : hashed_password}

    collection.insert_one(user_data)
    return True

def load_user(name):
    pass



