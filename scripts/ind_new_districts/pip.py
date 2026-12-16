"""Even-odd point-in-polygon for many points on few rows (cells of a Mollweide grid share their
latitude along a row), and for single points."""
import numpy as np


def edges(rings):
    a = np.concatenate([r[:-1] for r in rings]) if rings else np.zeros((0, 2))
    b = np.concatenate([r[1:] for r in rings]) if rings else np.zeros((0, 2))
    return a, b


def closed(r):
    r = np.asarray(r, dtype=float)
    return r if (r[0] == r[-1]).all() else np.vstack([r, r[:1]])


def rings_of(polygons):
    """flatten [[shell, hole...], ...] into closed rings."""
    return [closed(r) for p in polygons for r in p]


def point_in(rings, lon, lat):
    a, b = edges(rings)
    cross = (a[:, 1] > lat) != (b[:, 1] > lat)
    a, b = a[cross], b[cross]
    xs = a[:, 0] + (lat - a[:, 1]) * (b[:, 0] - a[:, 0]) / (b[:, 1] - a[:, 1])
    return bool((xs > lon).sum() % 2)


class Grid:
    """cells sorted by (lat, lon); rows of equal latitude."""

    def __init__(self, lat, lon):
        order = np.lexsort((lon, lat))
        self.order = order
        self.lat, self.lon = lat[order], lon[order]
        self.ulat, self.start = np.unique(self.lat, return_index=True)
        self.end = np.append(self.start[1:], len(self.lat))

    def inside(self, rings):
        """indices (into the sorted arrays) of cells inside rings."""
        a, b = edges(rings)
        lo, hi = a[:, 1].min(), a[:, 1].max()
        x0, x1 = min(a[:, 0].min(), b[:, 0].min()), max(a[:, 0].max(), b[:, 0].max())
        r0, r1 = np.searchsorted(self.ulat, lo), np.searchsorted(self.ulat, hi, side="right")
        ya, yb = a[:, 1], b[:, 1]
        out = []
        for r in range(r0, r1):
            y = self.ulat[r]
            s, e = self.start[r], self.end[r]
            row = self.lon[s:e]
            i0, i1 = np.searchsorted(row, x0), np.searchsorted(row, x1, side="right")
            if i0 >= i1:
                continue
            cross = (ya > y) != (yb > y)
            if not cross.any():
                continue
            aa, bb = a[cross], b[cross]
            xs = np.sort(aa[:, 0] + (y - aa[:, 1]) * (bb[:, 0] - aa[:, 0]) / (bb[:, 1] - aa[:, 1]))
            cnt = np.searchsorted(xs, row[i0:i1], side="right")
            hit = np.nonzero(cnt % 2 == 1)[0]
            if len(hit):
                out.append(s + i0 + hit)
        return np.concatenate(out) if out else np.zeros(0, dtype=np.int64)
