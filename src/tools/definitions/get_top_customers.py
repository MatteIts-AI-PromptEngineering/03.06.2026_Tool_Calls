from typing import Optional
from src.persistance.db_manager.DbManger import DBManager


def get_top_customers(n: Optional[int] = 5) -> list[dict] | dict:
    """
    Restituisce i primi N clienti per volume di acquisti.

    Args:
        n: numero di clienti da restituire (default: 5)

    Returns:
        Lista di dict con chiavi: first_name, last_name, customer_name, total_sales
    """
    try:
        if n is None:
            raise ValueError("n cannot be None")
        if not isinstance(n, int) or n <= 0:
            raise ValueError("n must be a positive integer")

        db = DBManager.get_instance()

        _query = """
            SELECT 
                CONTACTFIRSTNAME as first_name,
                CONTACTLASTNAME  as last_name,
                CUSTOMERNAME     as customer_name,
                ROUND(SUM(SALES), 2) as total_sales
            FROM sales_data
            GROUP BY CUSTOMERNAME, CONTACTFIRSTNAME, CONTACTLASTNAME
            ORDER BY total_sales DESC
            LIMIT ?
        """
        return db.fetch(_query, [n])

    except ValueError as e:
        return {"state": "error", "message": str(e)}


def tool_top_customers():
    return {
    "type": "function",
    "function": {
        "name": "get_top_customers",
        "description": '''Returns the top N customers by total sales.
        
        Use this tool when the user wants to:
        - Find the top customers by total sales
        
        Returns: A list of customers with customer_first_name, customer_last_name, and sales.
        Notes: Return only the top N customers by total sales.
        ''',
        'parameters': {
            'type': 'object',
            'properties': {
                'n': {
                    'type': 'integer',
                    'description': 'The number of customers to return'
                }
            },
            'required': ['n']
        },
    }
}