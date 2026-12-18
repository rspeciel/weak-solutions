"""Optional diagnostic for the short list, using macOS Accelerate."""
import ctypes as ct
import math
import sys
from ctypes.util import find_library
from pathlib import Path

from verify_blocks import MASKS, count_triangles

if __name__ == "__main__":
    where = Path("research/general-routes/2026-11-24-unrestricted-route-tests")
    sys.path.insert(0, str(where))
    import grid_masks as grid
    solver = ct.CDLL(find_library("Accelerate")).dsygv_
    spectra = {}
    for name, mask in MASKS.items():
        k, m = grid.mesh_matrices(sorted(mask))
        vals = list(grid.eigenvalues(solver, k, m, range(len(mask))))
        spectra[name] = vals
        a = count_triangles(mask)/2
        ratios = [4*math.pi*(i+1)/(v*a) for i, v in enumerate(vals)]
        first, second = sorted(range(len(mask)), key=lambda i: -ratios[i])[:2]
        print(name, int(2*a), first+1, ratios[first], ratios[second])
    for other in "BCDF":
        first_seen = {}
        for p in range(25, 170):
            names = ["8", "8S", "8"+other, "8S"+other]
            counts = tuple(sum(x < p/100 for x in spectra[key]) for key in names)
            defect = counts[1] + counts[2] - counts[0] - counts[3]
            if defect:
                first_seen.setdefault(defect, (p, counts))
        print(other, first_seen)
