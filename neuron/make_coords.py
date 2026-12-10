"""Write the axon coordinate files (mm) for COMSOL "From file" export.

coords/axon_xyz_d{distance}mm.txt       axon above the electrode: y = 0, z = distance
coords/axon_xyz_side_d{distance}mm.txt  axon beside the electrode: y = distance, z = SIDE_Z_MM
"""
import os
import numpy as np
from neuron import h, load_mechanisms

HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
DISTANCES_MM = [0.05, 0.1, 0.2, 0.5]
SIDE_DISTANCES_MM = [0.1, 0.2, 0.5]   # from the electrode axis
SIDE_Z_MM = -0.025                    # mid-height of the cylinder and cone

if os.getcwd().replace("\\", "/") != HERE:
    load_mechanisms(HERE)
h.load_file("stdrun.hoc")
h.load_file(HERE + "/mrg_axon.hoc")

secs = list(h.node) + list(h.MYSA) + list(h.FLUT) + list(h.STIN)
mid = h.node[int(h.axonnodes) // 2](0.5)
pos = np.array([h.distance(h.node[0](0.5), s(0.5)) for s in secs])
x_mm = (pos - h.distance(h.node[0](0.5), mid)) * 1e-3

os.makedirs(HERE + "/coords", exist_ok=True)
positions = [(f"d{d}mm", 0, d) for d in DISTANCES_MM]
positions += [(f"side_d{d}mm", d, SIDE_Z_MM) for d in SIDE_DISTANCES_MM]
for name, y, z in positions:
    xyz = np.column_stack([x_mm, np.full_like(x_mm, y), np.full_like(x_mm, z)])
    fname = f"{HERE}/coords/axon_xyz_{name}.txt"
    np.savetxt(fname, xyz, fmt="%.9g", delimiter="\t")
    print(fname, xyz.shape)
