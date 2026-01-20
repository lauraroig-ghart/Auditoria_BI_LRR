def ressaltar_estil(val):
    if val == "🔴":
        return "background-color: #ffb3b3; font-weight: bold;"
    if val == "🟠":
        return "background-color: #ffd699; font-weight: bold;"
    if val == "⚪":
        return "background-color: #e6e6e6;"

    if val == "SÍ":
        return "background-color: #ffcccc;"

    if isinstance(val, int) and val > 0:
        return "background-color: #ffd699;"

    if isinstance(val, str) and "/" in val:
        try:
            ok, total = val.split("/")
            if ok != total:
                return "background-color: #ffb3b3;"
        except:
            pass

    return ""
