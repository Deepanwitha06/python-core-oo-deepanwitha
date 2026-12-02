# Delivery Route Waypoints with Tuples

## Description

A Python program that processes delivery route coordinates represented as tuples. It identifies the starting point, ending point and bounding box of the route.

## Features

- Finds the first waypoint as the starting point.
- Finds the last waypoint as the ending point.
- Separates latitude and longitude values.
- Calculates minimum and maximum latitude and longitude.
- Returns the bounding box as a tuple.

## Logic Used

1. Store the delivery route coordinates as a list of tuples.
2. Access the first tuple using index `0` to get the starting point.
3. Access the last tuple using index `-1` to get the ending point.
4. Create two empty lists to store latitude and longitude values separately.
5. Iterate through the waypoints and extract latitude and longitude using tuple indexing.
6. Use `min()` and `max()` to calculate the minimum and maximum values.
7. Combine these values into a bounding box tuple.
8. Return the starting point, ending point and bounding box.

## Bounding Box Format

`(min_latitude, max_latitude, min_longitude, max_longitude)`

## Concepts Used

- Lists and tuples
- Tuple indexing
- Loops
- `min()` and `max()`
- Tuple immutability

## Output

Displays the starting point, ending point and calculated bounding box.

## Learning Outcome

Understanding how tuples store coordinate data and how lists can be used to calculate route boundaries.
