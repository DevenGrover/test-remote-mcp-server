import random
from fastmcp import FastMCP
import json

#Create an instance of FastMCP
mcp=FastMCP("Simple Calculator server")

#Tool to add two numbers
@mcp.tool
def add_numbers(a: int, b: int) -> int:
    """Add two numbers and return the result.
    Args: 
        a: The first number.
        b: The second number.
    Returns:
        The sum of a and b."""
    return a + b

#Tool to genrate a random number
@mcp.tool
def random_number(min_val: int=1, max_val: int=100) -> int:
    """Generate a random number with range.
    Args:
        min_value: Minimum value (default: 1)
        max_value: Maximum value (default: 100)

    Returns:
        A random integer between min_value and max_value.
    """
    return random.randint(min_val, max_val)

# Resources: Server information
@mcp.resource("info://server")
def server_info() -> str:
    """Get information about the server."""
    info = {
        "name": "Simple Calculator Server",
        "version": "1.0.0",
        "description": "A basic MCP server with math tools",
        "tools": ["add_numbers", "random_number"],
        "author": "Your Name"
    }
    return json.dumps(info, indent=2)

# Start the MCP server
if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
    #mcp.run