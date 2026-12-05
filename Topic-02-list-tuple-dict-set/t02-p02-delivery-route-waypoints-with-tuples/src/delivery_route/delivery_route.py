"""Program: Delivery Route Waypoints

Description:
Finds the starting point, ending point and bounding box
of a delivery route using latitude and longitude coordinates.

Concepts: List, tuple, loops, min() and max()."""

waypoints = [
    (13.08, 80.27),
    (13.00, 80.20),
    (12.97, 80.22)
]

def calculations(waypoints):
    # Get the first and last route coordinates.
    start = waypoints[0]
    end = waypoints[-1]

    lat = []
    long = []

    # Separate latitude and longitude values.
    for waypoint in waypoints:
        lat.append(waypoint[0])
        long.append(waypoint[1])

    # Find the minimum and maximum coordinates.
    max_lat = max(lat)
    min_lat = min(lat)
    max_long = max(long)
    min_long = min(long)

    # Return the bounding box as a tuple.
    return start, end, (min_lat, max_lat, min_long, max_long)


start, end, bounding_box = calculations(waypoints)
print("Start:", start)
print("End:", end)
print("Bounding Box:", bounding_box)
