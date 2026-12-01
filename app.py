print("STARTING APP")
import pyodbc
print("PYODBC IMPORTED")
try:
    conn = pyodbc.connect(
        "Driver={SQL Server};"
        "Server=wrong_server;"
        "Database=prod;"
        "UID=user;"
        "PWD=password;",
        timeout=5
    )
except Exception as e:
    print(e)
    raise