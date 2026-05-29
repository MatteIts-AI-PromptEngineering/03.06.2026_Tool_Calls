from src.tools.definitions.get_top_products_by_period import *
from src.tools.definitions.get_revenue_by_country import *
from src.tools.definitions.get_best_selling_products_year import *
from src.tools.definitions.get_top_customers import *
from src.tools.definitions.get_not_shipped_orders import *


def get_functions_db_map():
    return {
        "get_top_products_by_period": get_top_products_by_period,
        "get_revenue_by_country": get_revenue_by_country,
        "get_best_selling_products_year": get_best_selling_products_year,
        "get_top_customers": get_top_customers,
        "get_not_shipped_orders": get_not_shipped_orders
    }

def get_tools_db():
    return [
        tool_top_customers(),
        tool_get_top_products_by_period(),
        tool_get_revenue_by_country(),
        tool_best_selling_products_year(),
        tool_not_shipped_orders()
    ]