import requests

# Below dictionary named "parameters" is created to pass values of the keys to the API request sent to the
# link: "https://opentdb.com/api.php". Check the API link to see the API request need to submit these mendatory
# parameters to receive the data from the API endpoint successfully.
parameters = {
    "amount": 10,
    "type": "boolean",
    "category": 18 # This is Optional. We need to send this to receive the data (questions) on computer science
                   # related only.
}

response = requests.get(url="https://opentdb.com/api.php", params=parameters)
response.raise_for_status()
data = response.json()
# Received data is saved in the c=variable named "question_data" list which is a list of dictionary. Each of this
# dictionary has 1 question and its answer and some other parameters, all are in key: value format.
question_data = data["results"]
