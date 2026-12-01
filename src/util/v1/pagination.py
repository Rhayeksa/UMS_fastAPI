import math


def f(page_size: int, current_page: int, total_data: int = 0):
    return {
        "pageSize": page_size,
        "totalData": total_data if total_data else None,
        "totalPage": math.ceil(total_data/page_size) if total_data else None,
        "currentPage": current_page
    }
