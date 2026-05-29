from typing import Optional
from src.persistance.db_manager.DbManger import DBManager


def get_best_selling_products_year(
    year_id: int,
    n: Optional[int] = 5
) -> list[dict] | dict:
    """
    Restituisce i prodotti più venduti per un anno specifico.

    Args:
        year_id: anno obbligatorio. Es: 2003, 2004, 2005
        n:       numero di prodotti da restituire (default: 5)

    Returns:
        Lista di dict con chiavi: product_code, product_line, total_sales
    """
    try:
        if year_id is None:
            raise ValueError("year_id is required")
        if not isinstance(year_id, int):
            raise ValueError("year_id must be an integer")
        if n is None:
            raise ValueError("n cannot be None")
        if not isinstance(n, int) or n <= 0:
            raise ValueError("n must be a positive integer")

        db = DBManager.get_instance()

        _query = """
            SELECT 
                PRODUCTCODE              as product_code,
                PRODUCTLINE              as product_line,
                ROUND(SUM(SALES), 2)     as total_sales
            FROM sales_data
            WHERE YEAR_ID = ?
            GROUP BY PRODUCTCODE, PRODUCTLINE
            ORDER BY total_sales DESC
            LIMIT ?
        """
        return db.fetch(_query, [year_id, n])

    except ValueError as e:
        return {"state": "error", "message": str(e)}


def tool_best_selling_products_year():
    return {
    "type": "function",
    "function": {
        "name": "get_best_selling_products_year",
        "description": "Returns the products more sold in a specific year. Use it when user specify a year and want to know the best selling products. Default number of products returned is 5.",
        "parameters": {
            "type": "object",
            "properties": {
                "year_id": {
                    "type": "integer",
                    "description": "The year for which you want to know the best selling products."
                },
                "n": {
                    "type": "integer",
                    "description": "The number of top selling products to return. Must be a positive integer. Default is 5."
                }
            },
            "required": ["year_id"]
        }
    }
}