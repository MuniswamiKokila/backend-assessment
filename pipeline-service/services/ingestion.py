import requests

# Fetch all customer data from mock server using pagination
def fetch_all():
    page = 1
    all_data = []

    while True:
        # Call Flask API
        res = requests.get(f"http://mock-server:5000/api/customers?page={page}&limit=10")
        data = res.json()

        # Append data
        all_data.extend(data["data"])

        # Stop when no more data
        if len(data["data"]) < 10:
            break

        page += 1

    return all_data