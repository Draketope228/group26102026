import os
import redis
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).parent / ".env"
load_dotenv(env_path, override=True)

r = redis.Redis(
host=os.getenv("REDIS_HOST"),
port=int(os.getenv("REDIS_PORT")),
username=os.getenv("REDIS_USERNAME"),
password=os.getenv("REDIS_PASSWORD"),
decode_responses=True,
)

print("Redis connected:", r.ping())

r.set("shop:name", "Audi S8 D4")
r.set("shop:status", "active", ex=60)

shop_name = r.get("shop:name")
shop_status = r.get("shop:status")
print("Strings:", shop_name, shop_status)

r.delete("shop:products")
r.rpush("shop:products", "Phone")
r.lpush("shop:products", "Laptop")
r.rpush("shop:products", "Headphones")

products = r.lrange("shop:products", 0, -1)
print(" Lists (products):", products)

r.expire("shop:products", 300)

r.hset(
    "product:laptop",
    mapping={
        "name": "Audi S8 D4",
        "price": 35000,
        "quantity": 5,
    },
)

r.hset("product:laptop", "price", 37000)

laptop_all = r.hgetall("product:laptop")
laptop_price = r.hget("product:laptop", "price")
print(" Hashes (all):", laptop_all)
print(" Hashes (price):", laptop_price)

r.delete("shop:visitors")
for _ in range(5):
    r.incr("shop:visitors")

r.incrby("shop:visitors", 100)

visitors = r.get("shop:visitors")
print(" Counters (visitors):", visitors)

deleted_status = r.delete("shop:status")
deleted_products = r.delete("shop:products")
print(" Delete:", {"shop:status": deleted_status, "shop:products": deleted_products})