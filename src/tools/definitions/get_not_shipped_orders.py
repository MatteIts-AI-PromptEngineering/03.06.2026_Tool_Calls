from typing import Optional
from src.persistance.db_manager.DbManger import DBManager

def get_not_shipped_orders(
        query: Optional[str] = None
) -> Optional[dict]:
    """
    Args:
         query [default None]

    Return:
        Dict[product_code: str, status: str]
    """

    db = DBManager().get_instance()

    _query = 'SELECT PRODUCTCODE, STATUS FROM sales_data WHERE STATUS != Shipped ' + query

    return db.fetch(_query, [])


def tool_not_shipped_orders():
    return {
    'type': 'function',
    'function': {
        'name': 'get_not_shipped_orders',
        'description': '''Get not shipped orders from sales data.
        
        Use this tool when the user whats to:
        - Find the orders that is NOT shipped
        - Find the disputed orders
        - Find the orders in progress
        - Find the cancelled orders
        
        Returns: A list of orders with order_number and status
        Notes: Return only the orders that are not shipped 
        ''',
        'parameters': {
            'type': 'object',
            'properties': {
                'query': {
                    'type': 'string',
                    'description': 'A query to filter the orders'
                }
            },
            'required': ['query']

        }

    }
}
