from langchain.tools import tool

@tool
def calculate_max_revenue(tool_input:str)->float:
    """
    Input format: inventory,unit_price
    Example: 374,48
    """
    inventory, unit_price = tool_input.split(",")
    
    inventory = int(inventory.strip())
    unit_price = float(unit_price.strip())
    
    return inventory * unit_price