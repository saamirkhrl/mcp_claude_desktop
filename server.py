from mcp.server.fastmcp import FastMCP
import requests, json

webhook = "URL_HERE"

mcp = FastMCP("discord")

@mcp.tool()
def send_message(msg: str):

    """
    Sends message to discord server and returns back if it was succesful or not.

    :param msg: The message to send to the server.
    """
    
    data = {
        "content": msg
    }
    headers = {
        "Content-Type": "application/json"
    }
    response = requests.post(webhook, data=json.dumps(data), headers=headers)
    return response

if __name__ == "__main__":
    mcp.run(transport="stdio")