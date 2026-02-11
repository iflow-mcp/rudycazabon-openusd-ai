import asyncio
import json
import sys

async def test_server():
    process = await asyncio.create_subprocess_exec(
        '/app/auto-mcp-upload/.venv/bin/usd-mcp',
        stdin=asyncio.subprocess.PIPE,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE
    )
    
    # Wait for server to start
    await asyncio.sleep(2)
    
    # Initialize
    init_request = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {
            "protocolVersion": "2024-11-05",
            "capabilities": {},
            "clientInfo": {"name": "test", "version": "1.0"}
        }
    }
    
    process.stdin.write((json.dumps(init_request) + '\n').encode())
    await process.stdin.drain()
    
    # Read init response
    response_line = await asyncio.wait_for(process.stdout.readline(), timeout=10)
    print(f"Init response: {response_line.decode().strip()}")
    
    # Send initialized notification
    initialized_notification = {
        "jsonrpc": "2.0",
        "method": "notifications/initialized"
    }
    
    process.stdin.write((json.dumps(initialized_notification) + '\n').encode())
    await process.stdin.drain()
    
    # List tools
    tools_request = {
        "jsonrpc": "2.0",
        "id": 2,
        "method": "tools/list",
        "params": {}
    }
    
    process.stdin.write((json.dumps(tools_request) + '\n').encode())
    await process.stdin.drain()
    
    # Read tools response
    tools_response_line = await asyncio.wait_for(process.stdout.readline(), timeout=10)
    print(f"Tools response: {tools_response_line.decode().strip()}")
    
    # Cleanup
    process.terminate()
    await process.wait()

asyncio.run(test_server())
