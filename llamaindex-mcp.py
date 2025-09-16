import asyncio
from llama_index.tools.mcp import BasicMCPClient, McpToolSpec

async def main():
    try:
        # Try to connect to MCP server
        print("Attempting to connect to MCP server at 127.0.0.1:8000...")
        mcp_client = BasicMCPClient("http://127.0.0.1:8000/sse")
        mcp_tool = McpToolSpec(client=mcp_client)
        
        # Get the tools from the MCP server
        tools = await mcp_tool.to_tool_list_async()
        
        print("MCP Tool Metadata:")
        print("=" * 50)
        
        for i, tool in enumerate(tools, 1):
            print(f"\nTool {i}: {tool.metadata.name}")
            print(f"Description: {tool.metadata.description}")
            print(f"Function Schema: {tool.metadata.fn_schema_str}")
            print("-" * 30)
            
    except Exception as e:
        print(f"❌ Connection failed: {type(e).__name__}")
        print("📝 This means no MCP server is running on 127.0.0.1:8000")
        print("\n💡 To see MCP tool metadata, you need to:")
        print("   1. Start an MCP server on port 8000")
        print("   2. Or connect to an existing MCP server")
        print("   3. Or use a different MCP client configuration")
        print("\n🔧 Example MCP servers you could run:")
        print("   - Filesystem MCP server")
        print("   - Database MCP server") 
        print("   - Custom MCP server with your own tools")

if __name__ == "__main__":
    asyncio.run(main())