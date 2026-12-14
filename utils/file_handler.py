
import json
import os

def load_data(file_name, default_data):
#Checking and creating the folder
    if not os.path.exists("data"):
        os.mkdir("data")

    try:
        with open("data/" + file_name, "r") as file:
            data = json.load(file)

    except FileNotFoundError:
        data = default_data
        save_data(file_name, data)

    except json.JSONDecodeError:
        data = default_data

    return data


def save_data(file_name, data):

    if not os.path.exists("data"):
        os.mkdir("data")

    with open("data/" + file_name, "w") as file:
        json.dump(data, file, indent=4)
