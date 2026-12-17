# 3D Electrode Geometry Effects on Peripheral Nerve Activation

BIOMEDE 417 group project. COMSOL gives the extracellular potential for each electrode shape, then NEURON (MRG axon) finds the threshold current.

How it works

make_coords.py in the neuron folder writes the axon compartment positions to neuron/coords/axon_xyz_d{distance}mm.txt. In COMSOL, go to Results > Export > Data, set "Points to evaluate in" to From file, and pick the coordinate file for that distance. Save the export to comsol_exports/{shape}_d{distance}mm.txt, for example disc_d0.5mm.txt. Then run_threshold.py reads all the exports, finds the threshold for each one, and saves results/thresholds.csv. plot_figures.py makes all the figures in results as PNG files.

If your COMSOL model uses m instead of mm, run python convert_to_mm.py followed by the export files, from the neuron folder. It writes the mm version to comsol_exports.

COMSOL settings

Same for every geometry. Length unit in mm (the coordinate files are in mm). Applied current 1 mA. Tissue conductivity 0.2 S/m, R_domain at least 25 mm. Active (current-emitting) area 0.01 mm^2 in total, with no insulated faces. The electrode axis is the z-axis, the point of the electrode closest to the axon is at the origin, and the rest of the electrode goes down into -z.

Distance sweeps

The axon always runs along x from -11.5 to 11.5 mm, with the middle node at x = 0. No need to solve again between distances, just export with a different coordinate file.

| Sweep | Axon position (mm) | Coordinate file in neuron/coords | Export name in comsol_exports |
|---|---|---|---|
| Above the electrode | y = 0, z = 0.05, 0.1, 0.2, 0.5 | axon_xyz_d{distance}mm.txt | {shape}_d{distance}mm.txt |
| Beside the electrode | y = 0.1, 0.2, 0.5, z = -0.025 | axon_xyz_side_d{distance}mm.txt | {shape}_side_d{distance}mm.txt |

The side sweep checks whether the cylinder and cone have higher thresholds because of their shape, or only because the axon is above the tip while the rest of the electrode is further down. The distance is measured from the electrode axis, and z = -0.025 mm is the middle of the cylinder and cone. y = 0.05 is not used because the axon would be right under the disc and ring.

Status: both sweeps are done for all four electrodes.

Electrode geometry (December 17 update): no face of any electrode is insulated, so every face in contact with tissue emits current, and each electrode has a total active area of 0.01 mm². The disc and ring are zero-thickness surfaces embedded in tissue, so current leaves both faces and each face is 0.005 mm²: disc r = 39.89 µm, ring r = 30 to 49.92 µm. The cylinder (r = 22.08 µm) and cone (r = 33.805 µm) are 50 µm tall, and their area includes the base. The raw cylinder and cone exports are kept in comsol_exports as {shape}_corrected_d{distance}mm (unit m), and the new disc and ring exports in comsol_exports/corrected_ring_disc. The earlier disc and ring exports (r = 56.42 µm and 30 to 63.90 µm, 0.02 mm² active area) are kept in comsol_exports/old_disc_ring_A002 and are not used.

Results so far

Threshold current in uA, 0.1 ms cathodic pulse, axon above the electrode:

| Distance (mm) | Disc | Ring | Cylinder | Cone | Point source |
|---|---|---|---|---|---|
| 0.05 | 4.0 | 4.4 | 5.0 | 6.2 | 3.3 |
| 0.1 | 7.3 | 7.6 | 8.8 | 10.0 | 6.9 |
| 0.2 | 15.1 | 15.2 | 17.0 | 18.3 | 14.9 |
| 0.5 | 45.6 | 45.6 | 48.4 | 50.3 | 45.3 |

The disc has the lowest threshold of the four electrodes. The shape matters most up close: the cone needs 55% more current than the disc at 0.05 mm, but 10% more at 0.5 mm.

Axon beside the electrode (distance from the electrode axis, z = -0.025 mm):

| Distance (mm) | Disc | Ring | Cylinder | Cone |
|---|---|---|---|---|
| 0.1 | 7.0 | 6.9 | 7.0 | 7.0 |
| 0.2 | 14.8 | 14.8 | 14.8 | 14.8 |
| 0.5 | 45.6 | 45.3 | 45.3 | 45.6 |

Above the electrode the cone needs 14% more current than the cylinder at 0.1 mm. Beside the electrode all four shapes are within about 1%. The threshold search stops at 1%, so differences smaller than that do not mean anything.

Setup

Need NEURON 9 or newer, numpy and matplotlib. Compile the MRG mechanism once in the neuron folder: on Windows run mknrndll there (it makes nrnmech.dll), on Mac run nrnivmodl (refer to lecture tutorial). Then:

    cd neuron
    python make_coords.py      (only needed if the axon or distances change)
    python run_threshold.py    (reads ../comsol_exports/)
    python plot_figures.py

Mesh check

To compare meshes, put the mesh number in the shape name, for example disc-mesh1_d0.05mm.txt, disc-mesh2_d0.05mm.txt, and so on. Put these files in their own folder (like mesh_test) and run the script on that folder:

    python run_threshold.py ../mesh_test

Each mesh shows up as its own row in thresholds.csv. The mesh has converged when the threshold changes by less than about 2% between two refinements. Note that this run overwrites results/thresholds.csv, so run python run_threshold.py again afterwards before making figures.

Files

neuron/mrg_axon.hoc is the MRG axon model, taken from the course tutorial MRGaxon.hoc. neuron/AXNODE.mod is the node membrane mechanism, also from the course tutorial (originally McIntyre et al. 2002). neuron/run_threshold.py does the COMSOL to NEURON threshold search, e_extracellular = I(t) * V. neuron/make_coords.py writes the coordinate files for COMSOL. neuron/convert_to_mm.py converts exports from m to mm. neuron/plot_figures.py makes the figures, using the colors and sizes in neuron/figure_style.py.
