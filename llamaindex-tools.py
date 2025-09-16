from llama_index.tools.google import GmailToolSpec

tool_spec = GmailToolSpec()
tool_spec_list = tool_spec.to_tool_list()

print("Gmail Tool Metadata:")
print("=" * 50)

for i, tool in enumerate(tool_spec_list, 1):
    print(f"\nTool {i}: {tool.metadata.name}")
    print(f"Description: {tool.metadata.description}")
    print(f"Function Name: {tool.metadata.fn_schema_str}")
    print("-" * 30)