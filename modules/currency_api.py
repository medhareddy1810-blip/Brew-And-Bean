import requests


def currency_api():

    try:
        url = "https://open.er-api.com/v6/latest/INR"

        response = requests.get(url)

        data = response.json()

        print("\nCurrency Exchange Rates")
        print("1 INR =", data["rates"]["USD"], "USD")
        print("1 INR =", data["rates"]["EUR"], "EUR")

    except:
        print("Unable to fetch currency rates.")