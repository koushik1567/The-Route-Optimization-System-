
import matplotlib.pyplot as plt
import os

def plot_delivery_route(route, total_distance, output_folder="outputs"):
    """
    Visualizes the delivery route and saves the plot as an image.
    
    Args:
        route (list): The list of delivery locations (dictionaries) in order.
        total_distance (float): The total distance of the route.
        output_folder (str): The folder to save the generated plot image.
    """
    if not route:
        return

    # Extract coordinates for plotting
    x_coords = [loc['coords'][0] for loc in route]
    y_coords = [loc['coords'][1] for loc in route]
    names = [loc['name'] for loc in route]

    # Create a new figure and axes
    plt.figure(figsize=(10, 8))
    plt.plot(x_coords, y_coords, marker='o', linestyle='-', color='b', markersize=8)

    # Highlight the warehouse
    plt.scatter(x_coords[0], y_coords[0], color='r', s=200, label='Warehouse')

    # Annotate each location with its name
    for i, name in enumerate(names[:-1]):  # Skip the last one as it's the warehouse return
        plt.annotate(name, (x_coords[i], y_coords[i]), textcoords="offset points", xytext=(0,10), ha='center')

    # Configure plot appearance
    plt.title(f"Delivery Route Optimization\nTotal Distance: {total_distance:.2f} units", fontsize=14)
    plt.xlabel("X Coordinate", fontsize=12)
    plt.ylabel("Y Coordinate", fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend()

    # Create the output folder if it doesn't exist
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # Save the plot image
    save_path = os.path.join(output_folder, "route_plot.png")
    plt.savefig(save_path)
    print(f"Route plot saved successfully to: {save_path}")

    # Display the plot
    plt.show()
