import pyodbc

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