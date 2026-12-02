import requests 

def consulta_api(lat,lon): 
    dados_http = requests.get("https://api.open-meteo.com/v1/forecast", params={"latitude": lat, "longitude": lon, "current": "temperature_2m", "timezone": "America/Sao_Paulo"})
    resposta = dados_http.json()
    return resposta 



if __name__ == "__main__": 
    consulta_api(-15.78,-47.93)  #Colocando dados fixos apenas para testes iniciais