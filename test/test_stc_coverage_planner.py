import math

from geometry_msgs.msg import Point32, PolygonStamped
from gps_anchor.stc_coverage_planner import STCCoveragePlanner
import pytest
import rclpy


@pytest.fixture
def planner():
    rclpy.init()
    node = STCCoveragePlanner()
    yield node
    node.destroy_node()
    rclpy.shutdown()


def plan(planner, corners):
    msg = PolygonStamped()
    msg.polygon.points = [Point32(x=float(x), y=float(y)) for x, y in corners]
    path = planner.stc(msg)
    return [(p.pose.position.x, p.pose.position.y) for p in path.poses]


@pytest.mark.parametrize('corners', [
    [(0, 0), (30, 0), (30, 30), (0, 30)],
    [(0, 0), (120, 10), (40, 90)],
    [(0, 0), (60, 0), (60, 20), (20, 20), (20, 60), (0, 60)],
])
def test_path_covers_every_cell_in_single_steps(planner, corners):
    points = plan(planner, corners)
    polygon = [Point32(x=float(x), y=float(y)) for x, y in corners]
    step = planner.res

    expected = set()
    xs = [x for x, _ in corners]
    ys = [y for _, y in corners]
    for row in range(int((max(ys) - min(ys)) / step) + 1):
        for col in range(int((max(xs) - min(xs)) / step) + 1):
            x, y = min(xs) + col * step, min(ys) + row * step
            if planner.in_poly(x, y, polygon):
                expected.add((x, y))

    assert set(points) == expected
    assert points[0] == points[-1]
    for (x1, y1), (x2, y2) in zip(points, points[1:]):
        assert math.hypot(x2 - x1, y2 - y1) == pytest.approx(step)


def test_large_area_does_not_hit_recursion_limit(planner):
    side = 1000
    points = plan(planner, [(0, 0), (side, 0), (side, side), (0, side)])
    cells = len(set(points))
    assert cells > 100000
    assert len(points) == 2 * cells - 1


def test_polygon_with_too_few_points_gives_empty_path(planner):
    assert plan(planner, [(0, 0), (10, 0)]) == []
