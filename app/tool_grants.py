def can_access(tool_name):

    allowed_tools = [
        "search_deals",
        "get_deal"
    ]

    return tool_name in allowed_tools