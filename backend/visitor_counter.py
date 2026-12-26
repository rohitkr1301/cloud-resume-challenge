def increment_visitor_count(container):
    item = container.read_item("visitor-counter", "visitor-counter")
    item["count"] += 1
    item = container.replace_item("visitor-counter", item)
    return item["count"]