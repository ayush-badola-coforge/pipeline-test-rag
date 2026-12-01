import requests

with open("output.log", "r", encoding="utf-8") as f:
    error = f.read()

print("===== ERROR SENT TO RAG =====")
print(error)
print("=============================")

response = requests.post(
    "http://127.0.0.1:8000/api/incidents/solve",
    json={
        "error_message": error
    }
)

print(response.status_code)
print(response.json())