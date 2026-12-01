import requests

with open("output.log", "r", encoding="utf-16") as f:
    error = f.read()

print("Length:", len(error))
print("Content:")
print(repr(error))

print("===== ERROR SENT TO RAG =====")
print(repr(error))
print("=============================")

response = requests.post(
    "http://127.0.0.1:8000/api/incidents/solve",
    json={
        "error_message": error
    }
)

data = response.json()
print("Answer:", data["answer"])
print("Status:", response.status_code)
print("Response:", response.text)
