from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URL = "mongodb+srv://atlasuser:atlasuser123@atlascluster.ypbqxkp.mongodb.net/?appName=AtlasCluster"

client = MongoClient(MONGO_URL)

db = client["atlas_user_product_db"]

users_collection = db["users"]
products_collection = db["products"]