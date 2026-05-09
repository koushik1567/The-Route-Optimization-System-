from src.distance import calculate_euclidean_distance

def find_nearest_neighbor_route(locations):
    """
    Implements the Nearest Neighbor algorithm to find an optimized route.
    The first location is considered the warehouse (starting point).
    
    Args:
        locations (list): A list of dictionaries, each containing 'name' and 'coords'.
        
    Returns:
        tuple: (optimized_route, total_distance)
    """
    if not locations:
        return [], 0.0

    unvisited = locations.copy()
    current_location = unvisited.pop(0)  # Start from the warehouse
    route = [current_location]
    total_distance = 0.0

    while unvisited:
        # Find the nearest unvisited location
        nearest_location = None
        min_distance = float('inf')
        nearest_idx = -1

        for i, location in enumerate(unvisited):
            dist = calculate_euclidean_distance(current_location['coords'], location['coords'])
            if dist < min_distance:
                min_distance = dist
                nearest_location = location
                nearest_idx = i

        # Update the route and total distance
        total_distance += min_distance
        current_location = nearest_location
        route.append(current_location)
        unvisited.pop(nearest_idx)

    # Return to warehouse to complete the cycle
    warehouse = route[0]
    return_distance = calculate_euclidean_distance(current_location['coords'], warehouse['coords'])
    total_distance += return_distance
    route.append(warehouse)

    return route, total_distance
