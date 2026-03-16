from fastmcp import FastMCP
import random
import json

mcp = FastMCP('Simple Calculator Server')

@mcp.tool
def add(a: int, b: int) -> int:
    '''Add two numbers and return the result
        Args:
            a (int): The first number
            b (int): The second number
        Returns:
            (a+b) (int): The sum of the a and b
    '''
    return a + b

@mcp.tool
def random_number(min_value: int, max_value: int) -> int:
    '''Generate a random number between min_value and max_value
        Args:
            min_value (int): The minimum value of the random number
            max_value (int): The maximum value of the random number
        Returns:
            (int): A random number between min_value and max_value
    '''
    return random.randint(min_value, max_value)

# Resource server information
@mcp.resource('info://server')
def server_info() -> str:
    '''Get the server information
        Returns:
            (str): The server information in JSON format
    '''
    info = {
        'name': 'Simple Calculator Server',
        'description': 'A simple calculator server that can perform basic arithmetic operations and generate random numbers.',
        'version': '1.0.0',
        'tools': ['add', 'random_number'],
        'author': 'Your Name'
    }
    return json.dumps(info, indent=2)

if __name__ == '__main__':
    mcp.run(transport='http', host='0.0.0.0', port=8000)
