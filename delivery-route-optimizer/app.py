from flask import Flask, render_template, request, jsonify
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

from optimizer import find_nearest_neighbor_route
from distance import haversine_distance

app = Flask(__name__)

@app.route('/')
def index():
    """
    Renders the main HTML page for the delivery route optimizer.
    """
    return render_template('index.html')

@app.route('/optimize', methods=['POST'])
def optimize_route():
    """
    Receives a list of locations, optimizes the route using the Nearest Neighbor algorithm
    with Haversine distance, and returns the optimized route and total distance.
    """
    data = request.get_json()
    locations_data = data.get('locations') if data else None

    if not locations_data or len(locations_data) < 2:
        return jsonify({"error": "Please select at least two locations for optimization."}), 400

    formatted_locations = []
    for i, item in enumerate(locations_data):
        if isinstance(item, dict):
            coords = item.get('coords')
            name = item.get('name') or f"Location {i+1}"
        else:
            coords = item
            name = f"Location {i+1}"

        if not isinstance(coords, list) or len(coords) != 2:
            return jsonify({"error": "Each location must include [latitude, longitude] coordinates."}), 400

        formatted_locations.append({
            "name": name,
            "coords": coords
        })

    optimized_route, total_distance = find_nearest_neighbor_route(formatted_locations)

    # Prepare the response
    route_coords = [loc['coords'] for loc in optimized_route]
    route_names = [loc['name'] for loc in optimized_route]

    return jsonify({
        "route": route_coords,
        "route_names": route_names,
        "distance": round(total_distance, 2)
    })

if __name__ == '__main__':
    app.run(debug=True)
