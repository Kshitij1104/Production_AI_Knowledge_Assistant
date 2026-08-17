import sys

PYTHON = sys.executable

SERVERS = {

    "calculator": {
        "command": PYTHON,
        "args": [
            "-m",
            "mcp_client.servers.calculator_server"
        ],
    },

    "weather": {
        "command": PYTHON,
        "args": [
            "-m",
            "mcp_client.servers.weather_server"
        ],
    },

    "sql": {
        "command": PYTHON,
        "args": [
            "-m",
            "mcp_client.servers.sql_server"
        ],
    },
}