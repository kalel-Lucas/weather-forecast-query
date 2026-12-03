import requests 

def consulta_api(lat,lon): 
    dados_http = requests.get("https://api.open-meteo.com/v1/forecast", params={"latitude": lat, "longitude": lon, "current": "temperature_2m", "timezone": "America/Sao_Paulo"})
    resposta = dados_http.json()
    return resposta 

def formata_temperatura(dicionario):
    return f"Temperatura atual: {dicionario['current']['temperature_2m']} {dicionario['current_units']['temperature_2m']}"


if __name__ == "__main__":
    resposta_dict = consulta_api(-15.78,-47.93)
    texto = formata_temperatura(resposta_dict)
    print(texto)

