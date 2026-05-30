from typing import Optional
from src.persistance.db_manager.DbManger import DBManager

VALID_STATUSES = ("Resolved", "Cancelled", "On Hold", "Disputed", "In Process")

def get_not_shipped_orders(
        status: Optional[str] = None
) -> list[dict] | dict:
    """
    Restituisce gli ordini non spediti, con filtro opzionale per stato.

    Args:
        status: stato da filtrare (opzionale). Valori: "Resolved", "Cancelled", "On Hold", "Disputed", "In Process"

    Returns:
        Lista di dict con chiavi: product_code, status
    """
    try:
        if status is not None and status not in VALID_STATUSES:
            raise ValueError(f"status must be one of {VALID_STATUSES}")

        db = DBManager.get_instance()

        if status:
            _query = "SELECT PRODUCTCODE, STATUS FROM sales_data WHERE STATUS = ?"
            return db.fetch(_query, [status])
        else:
            _query = "SELECT PRODUCTCODE, STATUS FROM sales_data WHERE STATUS != 'Shipped'"
            return db.fetch(_query, [])

    except ValueError as e:
        return {"state": "error", "message": str(e)}


def tool_not_shipped_orders():
    return {
    'type': 'function',
    'function': {
        'name': 'get_not_shipped_orders',
        'description': '''Get not shipped orders from sales data.

        Use this tool when the user wants to:
        - Find the orders that are NOT shipped
        - Find the disputed orders
        - Find the orders in progress
        - Find the cancelled orders

        Returns: A list of orders with product_code and status.
        Notes: Returns only orders that are not shipped.
        ''',
        'parameters': {
            'type': 'object',
            'properties': {
                'status': {
                    'type': 'string',
                    'description': 'Filter by a specific status. Possible values: "Resolved", "Cancelled", "On Hold", "Disputed", "In Process". If not specified, returns all non-shipped orders.',
                    'enum': ["Resolved", "Cancelled", "On Hold", "Disputed", "In Process"]
                }
            },
            'required': []
        }
    }
}
