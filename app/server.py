from fastmcp import FastMCP
from app.tools import (
    get_inventory,
    get_pos,
    get_store,
    get_sku,
    get_supplier,
    create_replenishment,
    analyze_inventory
)


# create mcp server
mcp = FastMCP("Korral StoreLink MCP")

mcp.tool(get_inventory)
mcp.tool(get_pos)
mcp.tool(get_store)
mcp.tool(get_sku)
mcp.tool(get_supplier)
mcp.tool(create_replenishment)
mcp.tool(analyze_inventory)

if __name__ == "__main__":
    mcp.run()