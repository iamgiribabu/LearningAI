from mcp.server.mcpserver import MCPServer
import requests

mcp = MCPServer("Currency Converter")

# Define the MCP tool

@mcp.tool()
def convert_currency(
    amount: float,
    from_currency: str,
    to_currency: str
) -> str:
    """
    Convert an amount from one currency to another.

    Args:
        amount (float): Amount to be converted.
        from_currency (str): Source currency code (e.g., USD).
        to_currency (str): Target currency code (e.g., INR).

    Returns:
        str: Converted amount with source and target currency details.

    Raises:
        ValueError: If the amount is invalid or currency is unsupported.
    """
    # exchange_rates = {
    #     "USD": 83.50,
    #     "EUR": 90.20,
    #     "GBP": 105.50,
    #     "INR": 1.0
    # }

    # from_currency = from_currency.upper()
    # to_currency = to_currency.upper()

    # if amount <= 0:
    #     raise ValueError("Amount must be greater than zero")

    # if from_currency not in exchange_rates:
    #     raise ValueError(f"Unsupported currency: {from_currency}")

    # if to_currency not in exchange_rates:
    #     raise ValueError(f"Unsupported currency: {to_currency}")

    # # Convert source amount into INR first
    # amount_in_inr = amount * exchange_rates[from_currency]

    # # Convert INR into target currency
    # converted_amount = amount_in_inr / exchange_rates[to_currency]
    try:

        url = f"https://api.frankfurter.dev/v1/latest?base={from_currency}&symbols={to_currency}"

        response = requests.get(url,timeout=10)
        response.raise_for_status()
        data = response.json()
        rate = data['rates'].get(to_currency)

        if rate is None:
            return f"Could not find exchange rate for {from_currency} to {to_currency}"

        converted_amount = amount * rate
        return f"{amount} {from_currency} = {converted_amount:.2f} {to_currency} (Rate: {rate})"
    except requests.exceptions.RequestException as e :
        return f"Error converting timezone: {e}"

if __name__ == "__main__":
    mcp.run(transport="stdio")