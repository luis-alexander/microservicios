import requests

# Para hacer una solicitud a una API necesitamos la URL del endpoint y necesitamos headers (opcionales)

def request_info():
    url = 'http://localhost:5001/api/info'
    response = requests.get(url)
    return response.json()

# data = request_info()

# print(data)

# print(data.get('version'))

def request_sumar():
    url = 'http://localhost:5001/api/sumar'

    data = {
        'a' : 5,
        'b' : 3
    }

    response = requests.post(url,json=data)
    return response.json()

print(request_sumar())