# Cryptos-API-Basic

Aplicación full-stack básica que combina un backend en FastAPI con un frontend en Vue 3 para consultar información de criptomonedas utilizando datos públicos de CoinGecko.

El proyecto permite:

- Verificar que la API está activa  
- Consultar el precio de una criptomoneda específica  
- Mostrar las tres criptomonedas en tendencia  
- Ejecutar todo fácilmente mediante Docker Compose  

---

## Estructura del proyecto

```
GV_API/
|-- backend/
|   |-- main.py
|   |-- requirements.txt
|   `-- Dockerfile
|
|-- frontend/
|   |-- src/
|   |-- public/
|   |-- package.json
|   `-- Dockerfile
|
|-- docker-compose.yml
`-- .gitignore
```

---

## Backend

El backend está desarrollado con FastAPI y expone los siguientes endpoints:

### GET `/api/connection`

Devuelve un mensaje simple para comprobar que la API está activa.

Ejemplo de respuesta:

```json
{
  "message": "Correct connection"
}
```

---

### GET `/api/crypto?coin=bitcoin`

Consulta el precio de una criptomoneda en EUR y USD.

Ejemplo de petición:

```
/api/crypto?coin=ethereum
```

Ejemplo de respuesta:

```json
{
  "coin": "Ethereum",
  "eur": 3200,
  "usd": 3500
}
```

---

### GET `/api/trending`

Devuelve un listado con los nombres de las tres criptomonedas en tendencia según CoinGecko.

Ejemplo de respuesta:

```json
[
  "Bitcoin",
  "Solana",
  "Ethereum"
]
```

---

## Frontend

El frontend está desarrollado con Vue 3 y Vite. Permite:

- Verificar la conexión con el backend  
- Consultar una criptomoneda por nombre  
- Visualizar las criptomonedas en tendencia  
- Consumir la API mediante Axios  

El frontend se comunica directamente con los endpoints `/api/...` del backend.

---

## Ejecutar con Docker

Desde la raíz del proyecto:

```
docker compose up --build
```

Una vez levantado:

- Backend (Swagger):  
  http://localhost:8000/docs  

- Frontend:  
  http://localhost:4173  

---

## Tecnologías utilizadas

- Python 3  
- FastAPI  
- httpx  
- Vue 3  
- Vite  
- Axios  
- Docker  
- Docker Compose  
