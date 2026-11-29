from mcp.server.mcpserver import MCPServer
from pathlib import Path
import requests

mcp = MCPServer("Currency Converter")

@mcp.resource("file:///currencies.txt")
def get_currencies() -> str:
    """
    This function reads the contents of the 'currencies.txt' file and returns it as a string.

    Args:
        currencies.txt: A text file containing currency information.

    Returns:
        str: The contents of the 'currencies.txt' file as a string.

    """
    return Path(__file__).with_name("currencies.txt").read_text(encoding="utf-8")

@mcp.prompt(title="Currency Converter")
def currency_converter_prompt(user_input: str) -> str:
    return f"""You are a currency converter. 
    You will be given an amount, a source currency, and a target currency. 
    Your task is to convert the amount from the source currency to the target currency using the exchange rates provided in the 'currencies.txt' file.
    
    Rules:
    - Use the exchange rates from the 'currencies.txt' file to perform the conversion.
    - If the source or target currency is not found in the 'currencies.txt' file, return an error message indicating that the currency is unsupported.
    - If the amount is less than or equal to zero, return an error message indicating that the amount must be greater than zero.

    User's Currency Request: {user_input}
    """

if __name__ == "__main__":
    mcp.run(transport="stdio")