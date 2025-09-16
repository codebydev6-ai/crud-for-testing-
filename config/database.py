from pymongo import MongoClient

client = MongoClient("mongodb+srv://logindb:logindb@cluster0.khjboto.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")

db = client.test_crud_db

collection_name= db["test_crud_collection"]