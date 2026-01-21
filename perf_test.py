import time
import pandas as pd
from app import app

# -----------------------------
# 1. Load keywords CSV
# -----------------------------
try:
    df_keywords = pd.read_csv("keywords.csv")
    # Use the 'keyword' column as test messages
    messages = df_keywords['keyword'].tolist()
except FileNotFoundError:
    print("ERROR: keywords.csv not found in the current folder.")
    exit()
except KeyError:
    print("ERROR: CSV must have a column named 'keyword'.")
    exit()

# -----------------------------
# 2. Setup Flask test client
# -----------------------------
client = app.test_client()

# -----------------------------
# 3. Performance Test Parameters
# -----------------------------
iterations = 100  # Number of times to send each keyword

# -----------------------------
# 4. Start Performance Test
# -----------------------------
start_time = time.time()

for i in range(iterations):
    for msg in messages:
        response = client.post('/', data={'message': msg})
        assert response.status_code == 200

end_time = time.time()

# -----------------------------
# 5. Print Performance Results
# -----------------------------
total_requests = iterations * len(messages)
total_time = end_time - start_time
avg_time = total_time / total_requests

print(f"Total keywords tested: {len(messages)}")
print(f"Total requests: {total_requests}")
print(f"Total time: {total_time:.4f} seconds")
print(f"Average response time per request: {avg_time:.4f} seconds")
