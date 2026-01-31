import requests
import time
import random
import string

BASE_URL = "http://localhost:8000"
TOTAL_REQUESTS = 500

def random_url():
    suffix = ''.join(random.choices(string.ascii_lowercase, k=8))
    return f"https://example.com/{suffix}"

print(f"Starting load test: {TOTAL_REQUESTS} URLs")

start = time.time()

for i in range(TOTAL_REQUESTS):
    try:
        resp = requests.post(f"{BASE_URL}/shorten", json={"url": random_url()})
        if (i + 1) % 100 == 0:
            print(f"Created {i + 1} URLs")
    except Exception as e:
        print(f"Error: {e}")

duration = time.time() - start
rate = TOTAL_REQUESTS / duration

print(f"\n{'='*40}")
print(f"Load Test Complete!")
print(f"Total URLs: {TOTAL_REQUESTS}")
print(f"Duration: {duration:.2f} seconds")
print(f"Throughput: {rate:.2f} URLs/second")
print(f"{'='*40}")