# Delivery Route Optimization

## Project Description
The "Delivery Route Optimization" project aims to find the most efficient delivery route for a series of delivery locations, starting from a central warehouse and returning to it. This project uses a modular Python structure to organize its components and provides visualization of the optimized route.

## Problem Statement: Travelling Salesman Problem (TSP)
This project addresses a classic problem in optimization and computer science known as the **Travelling Salesman Problem (TSP)**. The goal of the TSP is to find the shortest possible route that visits a set of locations exactly once and returns to the starting point. Finding an exact solution to the TSP becomes exponentially difficult as the number of locations increases, making it a well-known NP-hard problem.

## Approach: Nearest Neighbor
To provide a practical and efficient solution, this project implements the **Nearest Neighbor** algorithm. The Nearest Neighbor algorithm is a "greedy" approach that follows these steps:
1. Start at the warehouse (starting location).
2. Visit the nearest unvisited location from the current position.
3. Repeat step 2 until all locations have been visited.
4. Return to the warehouse to complete the cycle.

While the Nearest Neighbor algorithm might not always find the absolute shortest route (it's a heuristic), it is fast, easy to implement, and generally provides a reasonably good solution for most scenarios.

## Project Structure
- `main.py`: Entry point for running the program.
- `requirements.txt`: Project dependencies (numpy, matplotlib).
- `data/sample_locations.json`: JSON file containing coordinates for delivery locations.
- `src/distance.py`: Module for Euclidean distance calculation.
- `src/optimizer.py`: Module implementing the Nearest Neighbor algorithm.
- `src/utils.py`: Utility functions for loading data and formatting output.
- `visualization/plot.py`: Module for plotting and saving the route graph.
- `outputs/`: Folder where the plotted route image is saved.

## How to Run the Project
1. **Clone the repository or download the files.**
2. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the program:**
   ```bash
   python main.py
   ```
4. **Check the output:**
   - The optimized route and total distance will be printed in the console.
   - A route visualization will be displayed and saved in the `outputs/` folder as `route_plot.png`.
