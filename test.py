import requests

from config.settings import settings

url = "https://clientapi_sandbox.portfoliopersonal.com/api/1.0/Account/LoginApi"

headers = {
    "AuthorizedClient": "API_CLI_REST",
    "ClientKey": "ppApiCliSB",
    "Content-Type": "application/json",
    "ApiKey": settings.PPI_API_KEY,
    "ApiSecret": settings.PPI_API_SECRET,
}

r = requests.post(url, headers=headers)

print(r.status_code)
print(r.text)