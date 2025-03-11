import requests

url = "https://fe97-34-133-180-22.ngrok-free.app/stream"
data = {"user_input": "Xin chào"}

with requests.post(url, json=data, stream=True) as response:
    for line in response.iter_lines():
        if line:
            print(line.decode("utf-8"))