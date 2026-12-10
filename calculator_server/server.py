from mcp.server import MCPServer

mcp = MCPServer("Calculator Server")

@mcp.tool("add")
def add(a: float, b: float) -> float:
    return a + b

@mcp.tool("subtract")
def subtract(a: float, b: float) -> float:
    return a - b

@mcp.tool("multiply")
def multiply(a: float, b: float) -> float:
    return a * b

@mcp.tool("divide")
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

if __name__ == "__main__":
    mcp.run()