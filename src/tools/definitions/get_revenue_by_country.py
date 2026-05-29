from typing import Optional
from src.persistance.db_manager.DbManger import DBManager


def get_revenue_by_country(country: Optional[str] = None) -> list[dict]:
    """
    Restituisce il fatturato totale per paese.
    Se viene passato un country specifico, filtra solo per quel paese.

    Args:
        country: nome del paese (opzionale). Es: "USA", "France"

    Returns:
        Lista di dict con chiavi: country, revenue
    """
    db = DBManager.get_instance()

    if country:
        _query = """
            SELECT COUNTRY, ROUND(SUM(SALES), 2) as revenue
            FROM sales_data
            WHERE COUNTRY = ?
            GROUP BY COUNTRY
        """
        return db.fetch(_query, [country])
    else:
        _query = """
            SELECT COUNTRY, ROUND(SUM(SALES), 2) as revenue
            FROM sales_data
            GROUP BY COUNTRY
            ORDER BY revenue DESC
        """
        return db.fetch(_query, [])


def tool_get_revenue_by_country():
    return {
    "type": "function",
    "function": {
        "name": "get_revenue_by_country",
        "description": "Returns the total revenue by country. Use it when the user asks for revenue, sales or total revenue by country or for a specific country.",
        "parameters": {
            "type": "object",
            "properties": {
                "country": {
                    "type": "string",
                    "description": "Country name in English. Ex: 'USA', 'France', 'Italy'. If not specified, returns revenue for all countries."
                }
            },
            "required": []
        }
    }
}