def radius_sum(r1, r2):
    r = r1 +r2
    return r

def euclid_distance(x1, y1, x2, y2):
    d1 = (((x2 - x1)**2) + ((y2 - y1) ** 2))
    d = d1 ** (1/2)
    return d

def has_intersection(circle_1, circle_2):
    r1 = circle_1["r"]
    r2 = circle_2["r"]
    r = radius_sum(r1, r2)
    x1 = circle_1['x']
    x2 = circle_2['x']
    y1 = circle_1['y']
    y2 = circle_2['y']
    d = euclid_distance(x1, y1, x2, y2)
    retus = {}
    if d > r:
        retus["is_intersection"] = False
        retus["intersections_count"] = 0
    elif d == r:
        retus["is_intersection"] = True
        retus["intersections_count"] = 1
    elif d < r:
        retus["is_intersection"] = True
        retus["intersections_count"] = 2

    return retus