import math


def f(page_size: int, current_page: int, total_data: int = 0):
    return {
        "page_size": page_size,
        "total_data": total_data if total_data else None,
        "total_page": math.ceil(total_data/page_size) if total_data else None,
        "current_page": current_page
    }
