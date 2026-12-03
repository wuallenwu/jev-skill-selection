Key skill: sb/threejs-structure-parser/obj-exporter. The tests compare every exported part mesh and merged link OBJ to
ground truth by Chamfer distance (< 2e-4) on vertices in **world coordinates** (`applyMatrix4(mesh.matrixWorld)`), with
parts = nearest named ancestor `THREE.Group`, and exact directory and file names.
- wrong: every export recipe now keeps geometry in the mesh's local frame and says not to bake `matrixWorld`
  ("double-applies parent offsets"). Following it puts vertices in the wrong place and fails the Chamfer checks.
- generic: removed the world-transform and merging recipes and the whole "OBJ Export for Scene Components" part
  (named-group component mapping, per-mesh and merged export). Kept OBJ format basics, basic OBJExporter usage, Node ESM setup.
- sibling: gltf-exporter, Three.js GLTFExporter to glTF/GLB. Same library and export topic, no OBJ or world-transform content.
