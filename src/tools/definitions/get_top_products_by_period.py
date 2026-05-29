from typing import Optional
from src.persistance.db_manager.DbManger import DBManager


def get_top_products_by_period(
    year_id: Optional[int] = None,
    qtr_id:  Optional[int] = None,
    n:       Optional[int] = 5
) -> list[dict] | dict:
    """
    Restituisce i prodotti più venduti, con filtro opzionale per anno e/o trimestre.

    Args:
        year_id: anno (opzionale). Es: 2003, 2004, 2005
        qtr_id:  trimestre (opzionale). Valori: 1, 2, 3, 4
        n:       numero di prodotti da restituire (default: 5)

    Returns:
        Lista di dict con chiavi: product_code, product_line, total_sales
    """
    try:
        if n is not None and (not isinstance(n, int) or n <= 0):
            raise ValueError("n must be a positive integer")
        if year_id is not None and not isinstance(year_id, int):
            raise ValueError("year_id must be an integer")
        if qtr_id is not None and qtr_id not in (1, 2, 3, 4):
            raise ValueError("qtr_id must be 1, 2, 3 or 4")

        db = DBManager.get_instance()

        filters = []
        params  = []

        if year_id is not None:
            filters.append("YEAR_ID = ?")
            params.append(year_id)
        if qtr_id is not None:
            filters.append("QTR_ID = ?")
            params.append(qtr_id)

        where_clause = f"WHERE {' AND '.join(filters)}" if filters else ""
        params.append(n)

        _query = f"""
            SELECT 
                PRODUCTCODE                  as product_code,
                PRODUCTLINE                  as product_line,
                ROUND(SUM(SALES), 2)         as total_sales
            FROM sales_data
            {where_clause}
            GROUP BY PRODUCTCODE, PRODUCTLINE
            ORDER BY total_sales DESC
            LIMIT ?
        """
        return db.fetch(_query, params)

    except ValueError as e:
        return {"state": "error", "message": str(e)}

def tool_get_top_products_by_period():
    return {
    "type": "function",
    "function": {
        "name": "get_top_products_by_period",
        "description": "Return the most sold products, optionally filtering by year or trimester. Use it when the user asks for the most sold products in a certain period, quarter or year.",
        "parameters": {
            "type": "object",
            "properties": {
                "year_id": {
                    "type": "integer",
                    "description": "Year of reference. Available values: 2003, 2004, 2005. Optional."
                },
                "qtr_id": {
                    "type": "integer",
                    "description": "Quarter of reference. Possible values: 1, 2, 3, 4. Optional."
                },
                "n": {
                    "type": "integer",
                    "description": "Number of products to return. Default 5."
                }
            },
            "required": []
        }
    }
}