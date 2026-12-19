import requests

# Step 1: Get the token
token_url = "https://example.com/oauth2/token"
client_id = "YOUR_CLIENT_ID"
client_secret = "YOUR_CLIENT_SECRET"

token_data = {
    "grant_type": "client_credentials",
    "client_id": client_id,
    "client_secret": client_secret
}

token_response = requests.post(token_url, data=token_data)
access_token = token_response.json()["access_token"]

# Step 2: Use the token in an API call
api_url = "https://example.com/api/resource"
headers = {
    "Authorization": f"Bearer {access_token}"
}
api_response = requests.get(api_url, headers=headers)

print(api_response.json())
