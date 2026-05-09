import json

def load_locations_from_json(file_path):
    """
    Loads delivery locations from a JSON file.
    
    Args:
        file_path (str): The path to the JSON file.
        
    Returns:
        list: A list of delivery locations (dictionaries).
    """
    with open(file_path, 'r') as f:
        return json.load(f)

def format_route_output(route):
    """
    Formats the route list into a readable string.
    
    Args:
        route (list): The list of locations in order.
        
    Returns:
        str: A formatted string showing the route sequence.
    """
    return " -> ".join([loc['name'] for loc in route])
