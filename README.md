# FatCat Forge

**Author:** FatCat  
**Project:** https://github.com/mike-wazouski-ai  
**Blender version:** 4.2 or newer (declared minimum)  
**License:** GNU GPL-3.0-or-later

FatCat Forge is a collection of tools for preparing and exporting game assets. It adds panels to the 3D View, UV Editor, and Image Editor.

## Installation

This repository contains several separate Blender add-ons. Install FatCat Forge as a standalone add-on:

1. Download the repository and extract it.
2. In Blender, open **Edit > Preferences > Add-ons** and choose **Install from Disk...**.
3. Select the `fatcat_forge` add-on package, or copy the `fatcat_forge` folder into Blender's `scripts/addons` directory.
4. Enable **FatCat Forge** in Preferences. Restart Blender if the add-on does not appear in the list.

## Where to find FatCat Forge

In the 3D View, press **N** to open the sidebar and select the **FatCat Forge** tab. Related panels are also available in the UV Editor and Image Editor. The add-on preferences let you hide individual panels and rename their sidebar categories.

## Tools

### Import and export

The **Export Tools** panel supports FBX, OBJ, and glTF export. Choose an export mode:

- **One-to-One:** export objects individually.
- **All-to-One:** export the selection as one file.
- **By Parent:** group exports by parent.
- **By Collection:** group exports by collection.

Options include output location, applying transforms, triangulating meshes, combining meshes, material handling, custom file names, FBX smoothing and engine settings, and glTF image and custom-property settings. Which options appear depends on the chosen format and export mode. Review the export path and options before starting an export.

### Materials and textures

Create palette textures, assign materials, manage vertex and viewport colors, remove unused materials, and find the texture used by the active material in the UV Editor or 3D View. Palette creation includes save-path and PBR workflow options.

### Origins and naming

Move an object's origin to its bounds' minimum, maximum, or middle on an axis, to the 3D cursor, to a specified coordinate, or to the selected mesh elements. The naming tools can number objects and rename bones. Other tools can copy collection names into object names using the selected naming style.

### UV tools

Add, remove, rename, and activate UV maps. Use the UV Mover panel in the UV Editor to move or scale islands in set steps and align them to UV-space corners. Packing options include copying the active UV layout, Smart UV Project, and Lightmap Pack.

### Other utilities

Additional tools include recalculating or flipping normals, clearing custom split normals, merging selected bones, and changing the active weight-paint brush blend mode.

## Basic workflow

1. Select the object or objects you want to work on.
2. Open the relevant FatCat Forge panel from the 3D View or UV Editor sidebar.
3. Choose the operation and review its settings in the panel or Blender's last-operation panel.
4. For export, choose the format, grouping mode, destination, and export options before running the export.

## Troubleshooting

- If a FatCat Forge panel is missing, open **Edit > Preferences > Add-ons > FatCat Forge** and confirm that the panel is enabled. Check its configured sidebar category as well.
- UV tools require a mesh with UV data; some operations require Edit Mode and selected geometry.
- Export options vary with the selected format and mode. If an exporter fails, confirm that the corresponding Blender exporter is available and that the destination folder is writable.

## License

FatCat Forge is released under the GNU General Public License, version 3 or later. See the license declaration in `blender_manifest.toml`.
