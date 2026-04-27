import itertools

with open("2025/09/input.txt") as f:
    data = f.read()

data = """
7,1
11,1
11,7
9,7
9,5
2,5
2,3
7,3
"""

tiles = []
for row in data.strip().split("\n"):
    x, y = [int(v) for v in row.split(",")]
    tiles.append((x, y))

# Part 1
largest_area = 0
for first, second in itertools.combinations(tiles, 2):
    x1, y1 = first
    x2, y2 = second
    area = (abs(x2 - x1) + 1) * (abs(y2 - y1) + 1)
    if area > largest_area:
        print(first, second, area)
        largest_area = area

print(f"Largest rectangle area with red corners: {largest_area}")

# Part 2
all_edges = list(itertools.pairwise(tiles + [tiles[0]]))

def line_parameters(start, end):
    # Parameters for a t + b for 0 <= t <= 1 and both coordinates
    x1, y1 = start
    x2, y2 = end
    ax, bx = x2 - x1, x1
    ay, by = y2 - y1, y1
    return (ax, bx), (ay, by)

assert line_parameters((0, 0), (5, 0)) == ((5, 0), (0, 0))
assert line_parameters((0, 0), (0, 3)) == ((0, 0), (3, 0))
assert line_parameters((0, 0), (2, 2)) == ((2, 0), (2, 0))
assert line_parameters((0, 2), (2, 0)) == ((2, 0), (-2, 2))
assert line_parameters((1, 3), (5, 7)) == ((4, 1), (4, 3))


def lines_intersection(first, second):
    # Solve for t
    #  ax1 t1 + bx1 = ax2 t2 + bx2
    #  ay1 t1 + by1 = ay2 t2 + by2

    # In matrix form:
    #    [ax1  -ax2] [t1]   [(bx2 - bx1)]
    #    [         ] [  ] = [           ]
    #    [ay1  -ay2] [t2]   [(by2 - by1)]
    #         A        t  =       b
    #
    # Solution: t = A^-1 b

    # Line parameters
    (ax1, bx1), (ay1, by1) = line_parameters(*first)
    (ax2, bx2), (ay2, by2) = line_parameters(*second)

    # Check if A is invertible; if not, the lines are parallel and they either not intersect, or they are overlapping
    det = ax1 * (-ay2) - (-ax2) * (ay1)
    if det == 0:
        # TODO: what to do with overlaps?
        return None, None

    # Compute t1 and t2
    #    t  =       A^-1            b
    #  [t1]    1  [-ay2  ax2] [(bx2 - bx1)]
    #  [  ] = --- [         ] [           ]
    #  [t2]   det [-ay1  ax1] [(by2 - by1)]
    t1 = 1 / det * ((-ay2) * (bx2 - bx1) + ax2 * (by2 - by1))
    t2 = 1 / det * ((-ay1) * (bx2 - bx1) + ax1 * (by2 - by1))
    #print(f"t1={t1}, t2={t2}, (x1, y1) = ({ax1 * t1 + bx1, ay1 * t1 + by1}), (x2, y2) = ({ax2 * t2 + bx2, ay2 * t2 + by2})")
    return t1, t2

assert lines_intersection(((0, 0), (4, 0)), ((1, 0), (2, 0))) == (None, None)
assert lines_intersection(((0, 0), (0, 4)), ((0, 1), (0, 2))) == (None, None)
assert lines_intersection(((0, 0), (1, 0)), ((0, 1), (1, 1))) == (None, None)
assert lines_intersection(((0, 0), (1, 1)), ((0, 1), (1, 0))) == (0.5, 0.5)

def lines_intersect(first, second):
    t1, t2 = lines_intersection(first, second)
    if (t1, t2) == (None, None):
        return False
    else:
        return 0 < t1 < 1 and 0 < t2 < 1

assert lines_intersect(((0, 0), (1, 0)), ((0, 1), (1, 1))) == False
assert lines_intersect(((0, 0), (1, 1)), ((0, 1), (1, 0))) == True


def inside_polygon(rect_edge):
    for poly_edge in all_edges:
        if lines_intersect(rect_edge, poly_edge):
            return False

    return True


def all_edges_in_polygon(first, second):
    x1, y1 = first
    x2, y2 = second
    rect_edges = [
        [(x1, y1), (x1, y2)],
        [(x1, y2), (x2, y2)],
        [(x2, y2), (x2, y1)],
        [(x2, y1), (x1, y1)]
    ]

    print(first, second, [inside_polygon(e) for e in rect_edges])
    return all(inside_polygon(e) for e in rect_edges)


largest_area = 0
for first, second in itertools.combinations(tiles, 2):
    x1, y1 = first
    x2, y2 = second
    area = (abs(x2 - x1) + 1) * (abs(y2 - y1) + 1)
    print(first, second, area)
    if area > largest_area and all_edges_in_polygon(first, second):
        largest_area = area

print(f"Largest rectangle area with red and green tiles only: {largest_area}")
