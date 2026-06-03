from src.persistance.db_manager.DbManger import DBManager


def get_revenue_by_quarter(year_id: int = None) -> list[dict] | dict:
    """
    Restituisce il fatturato totale aggregato per trimestre.

    Args:
        year_id: anno (opzionale). Es: 2003, 2004, 2005. Se omesso, aggrega tutti gli anni.

    Returns:
        Lista di dict con chiavi: qtr_id, total_sales
    """
    try:
        db = DBManager.get_instance()

        filters = []
        params = []

        if year_id is not None:
            filters.append("YEAR_ID = ?")
            params.append(year_id)

        where_clause = f"WHERE {' AND '.join(filters)}" if filters else ""

        _query = f"""
            SELECT
                QTR_ID                       as qtr_id,
                ROUND(SUM(SALES), 2)         as total_sales
            FROM sales_data
            {where_clause}
            GROUP BY QTR_ID
            ORDER BY total_sales DESC
        """
        return db.fetch(_query, params)

    except Exception as e:
        return {"state": "error", "message": str(e)}


def tool_get_revenue_by_quarter():
    return {
        "type": "function",
        "function": {
            "name": "get_revenue_by_quarter",
            "description": "Returns the total revenue aggregated by quarter. "
                           "Use this when the user asks which quarter had the best or worst sales performance. "
                           "Optionally filter by year.",
            "parameters": {
                "type": "object",
                "properties": {
                    "year_id": {
                        "type": "integer",
                        "description": "Year of reference. Available values: 2003, 2004, 2005. Optional."
                    }
                },
                "required": []
            }
        }
    }