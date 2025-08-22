"""Main entry point for USD MCP Server using FastMCP."""

import os
import sys

# Add the usd-mcp directory (parent of server) to Python path
# This allows the server package to be imported properly with relative imports
current_dir = os.path.dirname(os.path.abspath(__file__))
usd_mcp_dir = os.path.dirname(current_dir)
sys.path.insert(0, usd_mcp_dir)

# Import the server instance from the server package
from server.server import server


def main():
    """Main entry point for the USD MCP server."""
    # FastMCP servers use run() for stdio communication
    server.run()


if __name__ == "__main__":
    main()