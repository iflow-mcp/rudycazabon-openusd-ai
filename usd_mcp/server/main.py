"""Main entry point for USD MCP Server using FastMCP."""

# Import the server instance from the server package
from usd_mcp.server.server import server


def main():
    """Main entry point for the USD MCP server."""
    # FastMCP servers use run() for stdio communication
    server.run()


if __name__ == "__main__":
    main()
