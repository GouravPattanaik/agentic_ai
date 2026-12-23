import sys
from pydantic import BaseModel, Field
from langchain_core.tools import tool
from modules import get_menu,get_stock

class StockInput(BaseModel):
    item_id: str = Field(description="The menu item ID (e.g., '1', '2', '3').")


@tool("menuTool")
def menu_tool() -> list[dict]:
    """This is a tool to get information about the full menu of Namaste Eats Restaurant."""
    return get_menu()


@tool("stockTool", args_schema=StockInput)
def stock_tool(item_id: str) -> int | None:
    """This is a tool to fetch the stock availability of the item with item_id."""
    return get_stock(item_id)