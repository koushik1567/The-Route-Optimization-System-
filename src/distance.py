import numpy as np

def calculate_euclidean_distance(point1, point2):
    """
    Calculates the Euclidean distance between two points (x1, y1) and (x2, y2).
    
    Args:
        point1 (list or tuple): Coordinates of the first point [x, y].
        point2 (list or tuple): Coordinates of the second point [x, y].
        
    Returns:
        float: The Euclidean distance between point1 and point2.
    """
    p1 = np.array(point1)
    p2 = np.array(point2)
    return np.sqrt(np.sum((p1 - p2)**2))
