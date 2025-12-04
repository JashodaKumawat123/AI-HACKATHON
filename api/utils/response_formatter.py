def standard_response(status: str, data: dict = None, meta: dict = None):
    return {"status": status, "data": data or {}, "meta": meta or {}}
