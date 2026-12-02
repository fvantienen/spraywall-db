# Delfts Bleau Spraywall – 3D viewer

A web page that shows the photogrammetry scan of the Delfts Bleau spray wall in 3D, using [`<model-viewer>`](https://modelviewer.dev).

- `index.html`: the viewer
- `wall.glb`: the 3D model (16.7 MB, ~550k triangles, 4K JPEG textures), built from 41 iPhone photos with Apple Object Capture
- `wall-unfolded.jpg`: the flattened image of all wall surfaces, used for Boardsesh
- `make_glb.py`: how `wall.glb` was exported from the full-resolution model

To view it locally, run `python3 -m http.server` in this folder and open http://localhost:8000.
