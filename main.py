import os
from src.utils import load_locations_from_json, format_route_output
from src.optimizer import find_nearest_neighbor_route
from visualization.plot import plot_delivery_route

def main():
    """
    Main orchestration function to run the delivery route optimization project.
    """
    print("--- Delivery Route Optimization ---")

    # Load locations from sample data
    json_path = os.path.join("data", "sample_locations.json")
    locations = load_locations_from_json(json_path)

    # Find the optimized route using Nearest Neighbor algorithm
    optimized_route, total_distance = find_nearest_neighbor_route(locations)

    # Print the optimized route and total distance
    print(f"\nOptimized Route: {format_route_output(optimized_route)}")
    print(f"Total Distance: {total_distance:.2f} units")

    # Visualize and save the route plot
    plot_delivery_route(optimized_route, total_distance)

if __name__ == "__main__":
    main()
