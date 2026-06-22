def filter_inventory(inventory, keyword):
    filtered_inventory = [item for item in inventory if keyword in item]
    return filtered_inventory
