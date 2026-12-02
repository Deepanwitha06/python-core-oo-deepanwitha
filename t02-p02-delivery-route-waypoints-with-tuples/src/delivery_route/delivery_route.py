waypoints = [
    (13.08, 80.27),
    (13.00, 80.20),
    (12.97, 80.22)
]

def calculations(waypoints):
    start=waypoints[0]
    end=waypoints[-1]
    lat=[]
    long=[]
    
    for waypoint in waypoints:
        lat.append(waypoint[0])
        long.append(waypoint[1])

    max_lat=max(lat)
    min_lat=min(lat)
    max_long=max(long)
    min_long=min(long)

    return start,end,(min_lat,max_lat,min_long,max_long)

start,end,bounding_box=calculations(waypoints)
print("Start:",start)
print("End: ",end)
print("Building Box: ",bounding_box)