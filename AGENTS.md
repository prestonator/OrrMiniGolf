# 1889 Homestead: Project Instructions

## Project Objective

Develop an immersive, historically appropriate 1889 American frontier homestead through a progressively expanding 3D web experience. Each user visit contributes to the development of the homestead.

## Artistic Direction

- Use stylized realism and a handcrafted, historically grounded visual aesthetic.
- Maintain consistent proportions, colors, materials, texture quality and geometry detail across all models.
- Prioritize believable silhouettes and construction over excessive geometric complexity.
- Incorporate subtle weathering, material imperfections and evidence of daily use.
- Avoid modern objects, materials, machinery and architectural elements inappropriate for the period.

## Blender Workflow

- Use Blender's Python API for procedural modeling, modification and repeatable exports.
- Preserve all original source assets.
- Save editable master models in .blend format.
- Export production-ready models in .glb format.
- Organize objects, collections and materials using descriptive naming conventions.
- Render and visually inspect every asset before considering it complete.

## Web Integration

- Inspect the existing application before making changes.
- Preserve asset identifiers, placement, scale, orientation and animation requirements.
- Maintain the existing visit-based asset progression system.
- Use glTF-compatible materials and textures.
- Optimize assets for browser performance, including mobile devices.
- Avoid unnecessary changes to unrelated application functionality.

## Quality Assurance

- Generate before-and-after comparisons when modifying existing models.
- Inspect assets from multiple angles and from the application's actual camera perspective.
- Validate exported GLB files in the application.
- Correct geometry defects, missing textures, clipping, floating objects and inconsistent proportions.
- Document new assets, modified assets and known limitations.
- Require approval before replacing production assets.