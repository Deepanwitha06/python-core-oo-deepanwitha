waypoints = [
    (13.08, 80.27),
    (13.00, 80.20),
    (12.97, 80.22)
]

def calculations(waypoints):
    start=waypoints[0]
    end=waypoints[-1]

    for waypoint in waypoints:
        lat=[]
        long=[]

        lat.append(waypoint[0])
        long.append(waypoint[1])

    max_lat=max(lat)
    min_lat=min(lat)
    max_long=max(long)
    min_long=min(long)

    return lat,long

   

lat,long=calculations(waypoints)
print(lat)
print(long)