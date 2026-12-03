---
name: gltf-exporter
description: Three.js GLTFExporter utility for exporting 3D scenes, meshes and groups to glTF / GLB format. Use when converting Three.js scenes or object hierarchies to glTF for web viewers, Blender or game engines.
---

# GLTFExporter Guide

## When to Use
- Exporting a Three.js scene, group or mesh to `.gltf` (JSON) or `.glb` (binary)
- Keeping materials, the node hierarchy and animations in one file
- Handing a Three.js model to Blender, Unity or a web viewer

## Basic Usage

```javascript
import { GLTFExporter } from 'three/examples/jsm/exporters/GLTFExporter.js';

const exporter = new GLTFExporter();
exporter.parse(
  scene,
  (result) => {
    const json = JSON.stringify(result);
    fs.writeFileSync('scene.gltf', json);
  },
  (error) => console.error(error),
  { binary: false }
);
```

For a single binary file, pass `{ binary: true }` and write the returned `ArrayBuffer`:

```javascript
exporter.parse(scene, (glb) => fs.writeFileSync('scene.glb', Buffer.from(glb)), console.error, { binary: true });
```

## Useful Options

| Option | Meaning |
|---|---|
| `binary` | Write GLB instead of glTF JSON |
| `onlyVisible` | Skip objects with `visible = false` (default true) |
| `embedImages` | Inline textures as data URIs |
| `animations` | Array of `AnimationClip`s to include |
| `trs` | Write translation/rotation/scale instead of a matrix per node |

## Hierarchy

glTF keeps the node tree: every `Object3D` becomes a node with its own transform, and meshes reference shared
buffers. Groups are exported as empty nodes with children. Names are preserved, so give groups and meshes
readable names before exporting.

## Node.js Setup

GLTFExporter uses `FileReader` and `Blob` for binary output. In Node.js, polyfill them or use `binary: false`.

```json
// package.json
{ "type": "module" }
```

## Tips
- Call `exporter.parseAsync(scene, options)` for a Promise-based API.
- Large scenes: prefer GLB, which avoids base64 overhead.
- Validate output with the Khronos glTF Validator.
