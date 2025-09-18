from .tools import csv_resource
from fastmcp import FastMCP


# Create the FastMCP instance
mcp = FastMCP("test_mcp")

# Register the resource
# mcp.resource(get_sequence_info)
mcp.resource(csv_resource)

def main():
    """Main entry point for the application."""
    mcp.run()


if __name__ == "__main__":
    main()
