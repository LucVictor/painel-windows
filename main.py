import json
from fastapi import FastAPI
import subprocess


app = FastAPI()


@app.get("/")
async def home():
    return {"status": "online"}


@app.get("/iis/sites")
async def list_sites():

    result = subprocess.run(
        [
            "powershell",
            "-Command",
            """
            Import-Module WebAdministration;
            Get-Website |
            Select Name, State, PhysicalPath |
            ConvertTo-Json
            """
        ],
        capture_output=True,
        text=True
    )

    return json.loads(result.stdout)



@app.get("/iis/sites2")
async def list_sites2():

    result = subprocess.run(
    [
        r"C:\Windows\System32\inetsrv\appcmd.exe",
        "list",
        "site"
    ],
    capture_output=True,
    text=True
    )


    return {
    "stdout": result.stdout,
    "stderr": result.stderr
}
