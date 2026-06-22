import requests

url = "https://www.amiiboapi.com/api/amiibo/?name="

def get_amiibo(name:str):
    try:
        response = requests.get(url+name.lower())
        response.close()
        return response.json()["amiibo"]
    except KeyError:
        return {}


if __name__ == "__main__":
    result = get_amiibo("mario")
    for i in result: print(i)