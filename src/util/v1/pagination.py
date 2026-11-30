import math


def f(pageSize: int, currentPage: int, totalData: int = 0):
    return {
        "pageSize": pageSize,
        "totalData": totalData if totalData else None,
        "totalPage": math.ceil(totalData/pageSize) if totalData else None,
        "currentPage": currentPage
    }
