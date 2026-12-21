# Measured asset inventory

Blender world-space X/Y/Z; rotations in degrees. Units and limitations: see findings.md. Per-object file size is not defined inside a shared container. Duplicate files inherit measured contents from the exact SHA-256 match.

| File | Bytes | Meshes | Triangles | Bounds dimensions | Textures |
| --- | ---: | ---: | ---: | --- | ---: |
| `public/homestead.glb` | 858,728 | 33 | 110,619 | 272.855, 239.249, 29.588 | 8 |
| `asset-production/homestead-planning/homestead-review.blend` | 4,422,465 | 33 | 110,619 | 272.855, 239.249, 29.588 | 8 |
| `asset-production/homestead-review/homestead-review.blend` | 4,418,264 | 33 | 110,619 | 272.855, 239.249, 29.588 | 8 |
| `asset-production/test-output/test-20261220-175446-ff3825f0/test-asset.blend` | 133,421 | 11 | 1,880 | 200.000, 200.000, 2.190 | 0 |
| `asset-production/test-output/test-20261220-175446-ff3825f0/test-asset.glb` | 137,704 | 10 | 1,868 | 3.250, 5.300, 2.000 | 0 |
| `asset-production/test-output/test-20261220-175446-ff3825f0/test-source.glb` | 134,180 | 10 | 1,868 | 3.250, 5.300, 2.000 | 0 |
| `asset-production/test-output/test-20261220-175518-d848d850/test-asset.blend` | 133,481 | 11 | 1,880 | 200.000, 200.000, 2.190 | 0 |
| `asset-production/test-output/test-20261220-175518-d848d850/test-asset.glb` | 137,704 | 10 | 1,868 | 3.250, 5.300, 2.000 | 0 |
| `asset-production/test-output/test-20261220-175518-d848d850/test-source.glb` | 134,180 | 10 | 1,868 | 3.250, 5.300, 2.000 | 0 |
| `dist/homestead-final-transformed.glb` | 858,728 | 33 | 110,619 | 272.855, 239.249, 29.588 | 8 |
| `dist/homestead-final.glb` | 16,014,820 | 33 | 110,638 | 272.855, 239.250, 29.595 | 8 |
| `dist/homestead.glb` | 4,683,764 | 240 | 55,928 | 111.886, 110.100, 38.097 | 3 |
| `dist/homestead2.glb` | 4,670,632 | 240 | 55,648 | 111.886, 110.100, 31.907 | 3 |

## public/homestead.glb

SHA-256: `5a75e29aa42a45870be8f72b14218422c9f2f5d1f3821387691fdf8fbff4901b`

[Preview](previews/file-00.png)

| Object | Dimensions X/Y/Z | Origin X/Y/Z | Rotation XYZ degrees | Scale XYZ | Triangles | Materials |
| --- | --- | --- | --- | --- | ---: | --- |
| Big_Fan | 3.641, 3.698, 10.297 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1802 | Plants_Grass_Fan_Material |
| Bonfire | 2.336, 2.345, 1.435 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1053 | Bonfire_Well_Material |
| Cut_Tree | 8.581, 21.475, 0.954 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 792 | Tree_Fence_Sand_Material |
| Farm_House | 9.896, 14.068, 9.955 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 528 | Farm_House_Material |
| Fence | 54.505, 45.931, 1.138 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 774 | Tree_Fence_Sand_Material |
| Grass | 19.144, 4.328, 0.567 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1768 | Plants_Grass_Fan_Material |
| Ground.001 | 269.057, 239.249, 0.115 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 876 | Ground_Material |
| Hen | 0.724, 3.482, 0.691 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 7480 | Bonfire_Well_Material |
| Hen_House | 2.708, 4.697, 3.268 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1130 | Tent_Hen_House_Material |
| Horse | 2.515, 8.006, 3.962 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 10052 | Horse_Material |
| House | 9.450, 16.138, 7.050 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 3824 | House_Material |
| House_Part | 9.932, 15.485, 7.798 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 106 | Ground_Material |
| Lamp | 0.365, 0.365, 0.602 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 848 | Tent_Hen_House_Material |
| Out_Door | 2.337, 2.651, 1.049 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 160 | Tree_Fence_Sand_Material |
| Pant_Shirt_Hang | 0.137, 4.419, 1.998 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 548 | Tree_Fence_Sand_Material |
| Part | 2.732, 4.600, 1.952 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 2664 | Tent_Hen_House_Material |
| Pitch_Fork | 2.191, 1.895, 2.744 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 3616 | Tent_Hen_House_Material |
| Plant_Sand | 7.829, 8.611, 0.361 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 424 | Ground_Material |
| Plants | 7.001, 8.072, 2.032 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 45540 | Plants_Grass_Fan_Material |
| Road | 270.004, 23.551, 0.000 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 18 | Ground_Material |
| Sand_Stone | 8.207, 13.979, 0.855 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 536 | Tree_Fence_Sand_Material |
| Shovel4 | 2.195, 10.335, 1.500 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 3036 | Bonfire_Well_Material |
| Tent | 5.861, 28.604, 2.994 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 2984 | Tent_Hen_House_Material |
| Tree | 53.135, 63.778, 6.046 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 3264 | Tree_Fence_Sand_Material |
| Tree6 | 2.735, 2.601, 5.066 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 128 | Tree_Fence_Sand_Material |
| Trolley | 12.685, 6.518, 0.866 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1520 | Bonfire_Well_Material |
| Washroom | 1.840, 1.547, 3.112 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 832 | Tree_Fence_Sand_Material |
| Water_Basket | 0.554, 0.574, 0.520 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 404 | Tree_Fence_Sand_Material |
| Water_Shower | 0.618, 1.264, 0.952 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 524 | Bonfire_Well_Material |
| Well | 2.337, 2.345, 2.492 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 3712 | Bonfire_Well_Material |
| Wood | 1.300, 2.609, 0.507 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 108 | Tree_Fence_Sand_Material |
| green | 262.594, 190.370, 26.287 | 0.000, 0.000, 0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1408 | Material.001 |
| tree | 187.403, 138.227, 5.925 | 0.000, 0.000, 0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 8160 | Tree_Fence_Sand_Material |

### Materials

| Material | Base color RGBA | Metallic | Roughness | Image bindings |
| --- | --- | ---: | ---: | --- |
| Bonfire_Well_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Bonfire_Well_Material_BaseColor |
| Farm_House_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Farm_House_Material_BaseColor |
| Ground_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Ground_Material_BaseColor |
| Horse_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Horse_Material_BaseColor |
| House_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_House_Material_BaseColor |
| Material.001 | 0.282, 0.507, 0.143, 1.000 | 0.0 | 0.5 | None |
| Plants_Grass_Fan_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Plants_Grass_Fan_Material_BaseColor |
| Tent_Hen_House_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Tent_Hen_House_Material_BaseColor |
| Tree_Fence_Sand_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Tree_Fence_Sand_Material_BaseColor |

### Textures

| Image | Dimensions | Channels | Packed bytes |
| --- | --- | ---: | ---: |
| 01-Environment_FBX_Bonfire_Well_Material_BaseColor | [1024, 1024] | 4 | 17410 |
| 01-Environment_FBX_Farm_House_Material_BaseColor | [1024, 1024] | 4 | 28902 |
| 01-Environment_FBX_Ground_Material_BaseColor | [1024, 1024] | 4 | 47608 |
| 01-Environment_FBX_Horse_Material_BaseColor | [1024, 1024] | 4 | 38530 |
| 01-Environment_FBX_House_Material_BaseColor | [1024, 1024] | 4 | 19740 |
| 01-Environment_FBX_Plants_Grass_Fan_Material_BaseColor | [1024, 1024] | 4 | 14312 |
| 01-Environment_FBX_Tent_Hen_House_Material_BaseColor | [1024, 1024] | 4 | 21614 |
| 01-Environment_FBX_Tree_Fence_Sand_Material_BaseColor | [1024, 1024] | 4 | 11618 |

Animation actions: None.

## asset-production/homestead-planning/homestead-review.blend

SHA-256: `3f78be17bdcb90394ae70fe496b607ed65df95d57d5a0027d367645c62b51f9e`

[Preview](previews/file-01.png)

| Object | Dimensions X/Y/Z | Origin X/Y/Z | Rotation XYZ degrees | Scale XYZ | Triangles | Materials |
| --- | --- | --- | --- | --- | ---: | --- |
| Big_Fan | 3.641, 3.698, 10.297 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1802 | Plants_Grass_Fan_Material |
| Bonfire | 2.336, 2.345, 1.435 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1053 | Bonfire_Well_Material |
| Cut_Tree | 8.581, 21.475, 0.954 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 792 | Tree_Fence_Sand_Material |
| Farm_House | 9.896, 14.068, 9.955 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 528 | Farm_House_Material |
| Fence | 54.505, 45.931, 1.138 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 774 | Tree_Fence_Sand_Material |
| Grass | 19.144, 4.328, 0.567 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1768 | Plants_Grass_Fan_Material |
| Ground.001 | 269.057, 239.249, 0.115 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 876 | Ground_Material |
| Hen | 0.724, 3.482, 0.691 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 7480 | Bonfire_Well_Material |
| Hen_House | 2.708, 4.697, 3.268 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1130 | Tent_Hen_House_Material |
| Horse | 2.515, 8.006, 3.962 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 10052 | Horse_Material |
| House | 9.450, 16.138, 7.050 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 3824 | House_Material |
| House_Part | 9.932, 15.485, 7.798 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 106 | Ground_Material |
| Lamp | 0.365, 0.365, 0.602 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 848 | Tent_Hen_House_Material |
| Out_Door | 2.337, 2.651, 1.049 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 160 | Tree_Fence_Sand_Material |
| Pant_Shirt_Hang | 0.137, 4.419, 1.998 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 548 | Tree_Fence_Sand_Material |
| Part | 2.732, 4.600, 1.952 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 2664 | Tent_Hen_House_Material |
| Pitch_Fork | 2.191, 1.895, 2.744 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 3616 | Tent_Hen_House_Material |
| Plant_Sand | 7.829, 8.611, 0.361 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 424 | Ground_Material |
| Plants | 7.001, 8.072, 2.032 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 45540 | Plants_Grass_Fan_Material |
| Road | 270.004, 23.551, 0.000 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 18 | Ground_Material |
| Sand_Stone | 8.207, 13.979, 0.855 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 536 | Tree_Fence_Sand_Material |
| Shovel4 | 2.195, 10.335, 1.500 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 3036 | Bonfire_Well_Material |
| Tent | 5.861, 28.604, 2.994 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 2984 | Tent_Hen_House_Material |
| Tree | 53.135, 63.778, 6.046 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 3264 | Tree_Fence_Sand_Material |
| Tree6 | 2.735, 2.601, 5.066 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 128 | Tree_Fence_Sand_Material |
| Trolley | 12.685, 6.518, 0.866 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1520 | Bonfire_Well_Material |
| Washroom | 1.840, 1.547, 3.112 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 832 | Tree_Fence_Sand_Material |
| Water_Basket | 0.554, 0.574, 0.520 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 404 | Tree_Fence_Sand_Material |
| Water_Shower | 0.618, 1.264, 0.952 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 524 | Bonfire_Well_Material |
| Well | 2.337, 2.345, 2.492 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 3712 | Bonfire_Well_Material |
| Wood | 1.300, 2.609, 0.507 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 108 | Tree_Fence_Sand_Material |
| green | 262.594, 190.370, 26.287 | 0.000, 0.000, 0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1408 | Material.001 |
| tree | 187.403, 138.227, 5.925 | 0.000, 0.000, 0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 8160 | Tree_Fence_Sand_Material |

### Materials

| Material | Base color RGBA | Metallic | Roughness | Image bindings |
| --- | --- | ---: | ---: | --- |
| Bonfire_Well_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Bonfire_Well_Material_BaseColor |
| Farm_House_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Farm_House_Material_BaseColor |
| Ground_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Ground_Material_BaseColor |
| Horse_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Horse_Material_BaseColor |
| House_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_House_Material_BaseColor |
| Material.001 | 0.282, 0.507, 0.143, 1.000 | 0.0 | 0.5 | None |
| Plants_Grass_Fan_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Plants_Grass_Fan_Material_BaseColor |
| Tent_Hen_House_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Tent_Hen_House_Material_BaseColor |
| Tree_Fence_Sand_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Tree_Fence_Sand_Material_BaseColor |

### Textures

| Image | Dimensions | Channels | Packed bytes |
| --- | --- | ---: | ---: |
| 01-Environment_FBX_Bonfire_Well_Material_BaseColor | [1024, 1024] | 4 | 17410 |
| 01-Environment_FBX_Farm_House_Material_BaseColor | [1024, 1024] | 4 | 28902 |
| 01-Environment_FBX_Ground_Material_BaseColor | [1024, 1024] | 4 | 47608 |
| 01-Environment_FBX_Horse_Material_BaseColor | [1024, 1024] | 4 | 38530 |
| 01-Environment_FBX_House_Material_BaseColor | [1024, 1024] | 4 | 19740 |
| 01-Environment_FBX_Plants_Grass_Fan_Material_BaseColor | [1024, 1024] | 4 | 14312 |
| 01-Environment_FBX_Tent_Hen_House_Material_BaseColor | [1024, 1024] | 4 | 21614 |
| 01-Environment_FBX_Tree_Fence_Sand_Material_BaseColor | [1024, 1024] | 4 | 11618 |

Animation actions: None.

## asset-production/homestead-review/homestead-review.blend

SHA-256: `2fd296ddbdc7bc916ee230a194b231fa8f52d32172085ce17375361b256bdd75`

[Preview](previews/file-02.png)

| Object | Dimensions X/Y/Z | Origin X/Y/Z | Rotation XYZ degrees | Scale XYZ | Triangles | Materials |
| --- | --- | --- | --- | --- | ---: | --- |
| Big_Fan | 3.641, 3.698, 10.297 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1802 | Plants_Grass_Fan_Material |
| Bonfire | 2.336, 2.345, 1.435 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1053 | Bonfire_Well_Material |
| Cut_Tree | 8.581, 21.475, 0.954 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 792 | Tree_Fence_Sand_Material |
| Farm_House | 9.896, 14.068, 9.955 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 528 | Farm_House_Material |
| Fence | 54.505, 45.931, 1.138 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 774 | Tree_Fence_Sand_Material |
| Grass | 19.144, 4.328, 0.567 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1768 | Plants_Grass_Fan_Material |
| Ground.001 | 269.057, 239.249, 0.115 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 876 | Ground_Material |
| Hen | 0.724, 3.482, 0.691 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 7480 | Bonfire_Well_Material |
| Hen_House | 2.708, 4.697, 3.268 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1130 | Tent_Hen_House_Material |
| Horse | 2.515, 8.006, 3.962 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 10052 | Horse_Material |
| House | 9.450, 16.138, 7.050 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 3824 | House_Material |
| House_Part | 9.932, 15.485, 7.798 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 106 | Ground_Material |
| Lamp | 0.365, 0.365, 0.602 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 848 | Tent_Hen_House_Material |
| Out_Door | 2.337, 2.651, 1.049 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 160 | Tree_Fence_Sand_Material |
| Pant_Shirt_Hang | 0.137, 4.419, 1.998 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 548 | Tree_Fence_Sand_Material |
| Part | 2.732, 4.600, 1.952 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 2664 | Tent_Hen_House_Material |
| Pitch_Fork | 2.191, 1.895, 2.744 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 3616 | Tent_Hen_House_Material |
| Plant_Sand | 7.829, 8.611, 0.361 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 424 | Ground_Material |
| Plants | 7.001, 8.072, 2.032 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 45540 | Plants_Grass_Fan_Material |
| Road | 270.004, 23.551, 0.000 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 18 | Ground_Material |
| Sand_Stone | 8.207, 13.979, 0.855 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 536 | Tree_Fence_Sand_Material |
| Shovel4 | 2.195, 10.335, 1.500 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 3036 | Bonfire_Well_Material |
| Tent | 5.861, 28.604, 2.994 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 2984 | Tent_Hen_House_Material |
| Tree | 53.135, 63.778, 6.046 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 3264 | Tree_Fence_Sand_Material |
| Tree6 | 2.735, 2.601, 5.066 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 128 | Tree_Fence_Sand_Material |
| Trolley | 12.685, 6.518, 0.866 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1520 | Bonfire_Well_Material |
| Washroom | 1.840, 1.547, 3.112 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 832 | Tree_Fence_Sand_Material |
| Water_Basket | 0.554, 0.574, 0.520 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 404 | Tree_Fence_Sand_Material |
| Water_Shower | 0.618, 1.264, 0.952 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 524 | Bonfire_Well_Material |
| Well | 2.337, 2.345, 2.492 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 3712 | Bonfire_Well_Material |
| Wood | 1.300, 2.609, 0.507 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 108 | Tree_Fence_Sand_Material |
| green | 262.594, 190.370, 26.287 | 0.000, 0.000, 0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1408 | Material.001 |
| tree | 187.403, 138.227, 5.925 | 0.000, 0.000, 0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 8160 | Tree_Fence_Sand_Material |

### Materials

| Material | Base color RGBA | Metallic | Roughness | Image bindings |
| --- | --- | ---: | ---: | --- |
| Bonfire_Well_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Bonfire_Well_Material_BaseColor |
| Farm_House_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Farm_House_Material_BaseColor |
| Ground_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Ground_Material_BaseColor |
| Horse_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Horse_Material_BaseColor |
| House_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_House_Material_BaseColor |
| Material.001 | 0.282, 0.507, 0.143, 1.000 | 0.0 | 0.5 | None |
| Plants_Grass_Fan_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Plants_Grass_Fan_Material_BaseColor |
| Tent_Hen_House_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Tent_Hen_House_Material_BaseColor |
| Tree_Fence_Sand_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Tree_Fence_Sand_Material_BaseColor |

### Textures

| Image | Dimensions | Channels | Packed bytes |
| --- | --- | ---: | ---: |
| 01-Environment_FBX_Bonfire_Well_Material_BaseColor | [1024, 1024] | 4 | 17410 |
| 01-Environment_FBX_Farm_House_Material_BaseColor | [1024, 1024] | 4 | 28902 |
| 01-Environment_FBX_Ground_Material_BaseColor | [1024, 1024] | 4 | 47608 |
| 01-Environment_FBX_Horse_Material_BaseColor | [1024, 1024] | 4 | 38530 |
| 01-Environment_FBX_House_Material_BaseColor | [1024, 1024] | 4 | 19740 |
| 01-Environment_FBX_Plants_Grass_Fan_Material_BaseColor | [1024, 1024] | 4 | 14312 |
| 01-Environment_FBX_Tent_Hen_House_Material_BaseColor | [1024, 1024] | 4 | 21614 |
| 01-Environment_FBX_Tree_Fence_Sand_Material_BaseColor | [1024, 1024] | 4 | 11618 |

Animation actions: None.

## asset-production/test-output/test-20261220-175446-ff3825f0/test-asset.blend

SHA-256: `1506d0f7d9b10172cee8128ad4be2badb6ae169f63f1d8b14ede56f1f27f0982`

[Preview](previews/file-03.png)

| Object | Dimensions X/Y/Z | Origin X/Y/Z | Rotation XYZ degrees | Scale XYZ | Triangles | Materials |
| --- | --- | --- | --- | --- | ---: | --- |
| Cup marker | 0.440, 0.440, 0.012 | 0.000, 1.650, 0.132 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Cup |
| End rail | 3.000, 0.150, 0.400 | 0.000, -2.575, 0.220 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |
| End rail.001 | 3.000, 0.150, 0.400 | 0.000, 2.575, 0.220 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |
| Flag | 0.600, 0.035, 0.350 | 0.300, 1.650, 1.650 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 12 | Flag red |
| Flagpole | 0.035, 0.035, 1.750 | 0.000, 1.650, 1.000 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 12 | Golf ball |
| Golf ball | 0.260, 0.260, 0.260 | 0.200, -1.700, 0.255 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 528 | Golf ball |
| Green | 3.000, 5.000, 0.250 | 0.000, 0.000, 0.000 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Putting green |
| Obstacle | 1.620, 0.300, 0.450 | 0.000, 0.000, 0.350 | 0.000, -0.000, 0.000 | 1.350, 1.000, 1.000 | 188 | Modified golden obstacle |
| Preview floor | 200.000, 200.000, 0.150 | 0.000, 0.000, -0.240 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 12 | Studio floor |
| Side rail | 0.150, 5.300, 0.400 | -1.550, 0.000, 0.220 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |
| Side rail.001 | 0.150, 5.300, 0.400 | 1.550, 0.000, 0.220 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |

### Materials

| Material | Base color RGBA | Metallic | Roughness | Image bindings |
| --- | --- | ---: | ---: | --- |
| Cup | 0.015, 0.022, 0.018, 1.000 | 0.0 | 0.6499999761581421 | None |
| Flag red | 0.800, 0.035, 0.025, 1.000 | 0.0 | 0.6499999761581421 | None |
| Golf ball | 0.950, 0.920, 0.790, 1.000 | 0.0 | 0.30000001192092896 | None |
| Modified golden obstacle | 0.950, 0.500, 0.055, 1.000 | 0.0 | 0.6499999761581421 | None |
| Putting green | 0.060, 0.380, 0.160, 1.000 | 0.0 | 0.6499999761581421 | None |
| Studio floor | 0.055, 0.075, 0.105, 1.000 | 0.0 | 0.6499999761581421 | None |
| Warm wood rails | 0.460, 0.220, 0.070, 1.000 | 0.0 | 0.6499999761581421 | None |

### Textures

| Image | Dimensions | Channels | Packed bytes |
| --- | --- | ---: | ---: |
| No image textures | — | — | — |

Animation actions: None.

## asset-production/test-output/test-20261220-175446-ff3825f0/test-asset.glb

SHA-256: `601642ae23f15a5375d785cae777ad539f7fffc7e31eaa0b9b3ae59496452ed2`

[Preview](previews/file-04.png)

| Object | Dimensions X/Y/Z | Origin X/Y/Z | Rotation XYZ degrees | Scale XYZ | Triangles | Materials |
| --- | --- | --- | --- | --- | ---: | --- |
| Cup marker | 0.440, 0.440, 0.012 | 0.000, 1.650, 0.132 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Cup |
| End rail | 3.000, 0.150, 0.400 | 0.000, -2.575, 0.220 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |
| End rail.001 | 3.000, 0.150, 0.400 | 0.000, 2.575, 0.220 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |
| Flag | 0.600, 0.035, 0.350 | 0.300, 1.650, 1.650 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 12 | Flag red |
| Flagpole | 0.035, 0.035, 1.750 | 0.000, 1.650, 1.000 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 12 | Golf ball |
| Golf ball | 0.260, 0.260, 0.260 | 0.200, -1.700, 0.255 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 528 | Golf ball |
| Green | 3.000, 5.000, 0.250 | 0.000, 0.000, 0.000 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Putting green |
| Obstacle | 1.620, 0.300, 0.450 | 0.000, 0.000, 0.350 | 0.000, -0.000, 0.000 | 1.350, 1.000, 1.000 | 188 | Modified golden obstacle |
| Side rail | 0.150, 5.300, 0.400 | -1.550, 0.000, 0.220 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |
| Side rail.001 | 0.150, 5.300, 0.400 | 1.550, 0.000, 0.220 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |

### Materials

| Material | Base color RGBA | Metallic | Roughness | Image bindings |
| --- | --- | ---: | ---: | --- |
| Cup | 0.015, 0.022, 0.018, 1.000 | 0.0 | 0.6499999761581421 | None |
| Flag red | 0.800, 0.035, 0.025, 1.000 | 0.0 | 0.6499999761581421 | None |
| Golf ball | 0.950, 0.920, 0.790, 1.000 | 0.0 | 0.30000001192092896 | None |
| Modified golden obstacle | 0.950, 0.500, 0.055, 1.000 | 0.0 | 0.6499999761581421 | None |
| Putting green | 0.060, 0.380, 0.160, 1.000 | 0.0 | 0.6499999761581421 | None |
| Warm wood rails | 0.460, 0.220, 0.070, 1.000 | 0.0 | 0.6499999761581421 | None |

### Textures

| Image | Dimensions | Channels | Packed bytes |
| --- | --- | ---: | ---: |
| No image textures | — | — | — |

Animation actions: None.

## asset-production/test-output/test-20261220-175446-ff3825f0/test-source.glb

SHA-256: `ba7ba2d878bcc9b80d68e63a609da878ca2a224a070f021771f21e53fec5b69a`

[Preview](previews/file-05.png)

| Object | Dimensions X/Y/Z | Origin X/Y/Z | Rotation XYZ degrees | Scale XYZ | Triangles | Materials |
| --- | --- | --- | --- | --- | ---: | --- |
| Cup marker | 0.440, 0.440, 0.012 | 0.000, 1.650, 0.132 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Cup |
| End rail | 3.000, 0.150, 0.400 | 0.000, -2.575, 0.220 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |
| End rail.001 | 3.000, 0.150, 0.400 | 0.000, 2.575, 0.220 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |
| Flag | 0.600, 0.035, 0.350 | 0.300, 1.650, 1.650 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 12 | Flag red |
| Flagpole | 0.035, 0.035, 1.750 | 0.000, 1.650, 1.000 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 12 | Golf ball |
| Golf ball | 0.260, 0.260, 0.260 | 0.200, -1.700, 0.255 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 528 | Golf ball |
| Green | 3.000, 5.000, 0.250 | 0.000, 0.000, 0.000 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Putting green |
| Obstacle | 1.200, 0.300, 0.450 | 0.000, 0.000, 0.350 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |
| Side rail | 0.150, 5.300, 0.400 | -1.550, 0.000, 0.220 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |
| Side rail.001 | 0.150, 5.300, 0.400 | 1.550, 0.000, 0.220 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |

### Materials

| Material | Base color RGBA | Metallic | Roughness | Image bindings |
| --- | --- | ---: | ---: | --- |
| Cup | 0.015, 0.022, 0.018, 1.000 | 0.0 | 0.6499999761581421 | None |
| Flag red | 0.800, 0.035, 0.025, 1.000 | 0.0 | 0.6499999761581421 | None |
| Golf ball | 0.950, 0.920, 0.790, 1.000 | 0.0 | 0.30000001192092896 | None |
| Putting green | 0.060, 0.380, 0.160, 1.000 | 0.0 | 0.6499999761581421 | None |
| Warm wood rails | 0.460, 0.220, 0.070, 1.000 | 0.0 | 0.6499999761581421 | None |

### Textures

| Image | Dimensions | Channels | Packed bytes |
| --- | --- | ---: | ---: |
| No image textures | — | — | — |

Animation actions: None.

## asset-production/test-output/test-20261220-175518-d848d850/test-asset.blend

SHA-256: `466cde7c165433010938ea56820f7338f7c36343ca642de6be9c086f839b579a`

[Preview](previews/file-06.png)

| Object | Dimensions X/Y/Z | Origin X/Y/Z | Rotation XYZ degrees | Scale XYZ | Triangles | Materials |
| --- | --- | --- | --- | --- | ---: | --- |
| Cup marker | 0.440, 0.440, 0.012 | 0.000, 1.650, 0.132 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Cup |
| End rail | 3.000, 0.150, 0.400 | 0.000, -2.575, 0.220 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |
| End rail.001 | 3.000, 0.150, 0.400 | 0.000, 2.575, 0.220 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |
| Flag | 0.600, 0.035, 0.350 | 0.300, 1.650, 1.650 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 12 | Flag red |
| Flagpole | 0.035, 0.035, 1.750 | 0.000, 1.650, 1.000 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 12 | Golf ball |
| Golf ball | 0.260, 0.260, 0.260 | 0.200, -1.700, 0.255 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 528 | Golf ball |
| Green | 3.000, 5.000, 0.250 | 0.000, 0.000, 0.000 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Putting green |
| Obstacle | 1.620, 0.300, 0.450 | 0.000, 0.000, 0.350 | 0.000, -0.000, 0.000 | 1.350, 1.000, 1.000 | 188 | Modified golden obstacle |
| Preview floor | 200.000, 200.000, 0.150 | 0.000, 0.000, -0.240 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 12 | Studio floor |
| Side rail | 0.150, 5.300, 0.400 | -1.550, 0.000, 0.220 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |
| Side rail.001 | 0.150, 5.300, 0.400 | 1.550, 0.000, 0.220 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |

### Materials

| Material | Base color RGBA | Metallic | Roughness | Image bindings |
| --- | --- | ---: | ---: | --- |
| Cup | 0.015, 0.022, 0.018, 1.000 | 0.0 | 0.6499999761581421 | None |
| Flag red | 0.800, 0.035, 0.025, 1.000 | 0.0 | 0.6499999761581421 | None |
| Golf ball | 0.950, 0.920, 0.790, 1.000 | 0.0 | 0.30000001192092896 | None |
| Modified golden obstacle | 0.950, 0.500, 0.055, 1.000 | 0.0 | 0.6499999761581421 | None |
| Putting green | 0.060, 0.380, 0.160, 1.000 | 0.0 | 0.6499999761581421 | None |
| Studio floor | 0.055, 0.075, 0.105, 1.000 | 0.0 | 0.6499999761581421 | None |
| Warm wood rails | 0.460, 0.220, 0.070, 1.000 | 0.0 | 0.6499999761581421 | None |

### Textures

| Image | Dimensions | Channels | Packed bytes |
| --- | --- | ---: | ---: |
| No image textures | — | — | — |

Animation actions: None.

## asset-production/test-output/test-20261220-175518-d848d850/test-asset.glb

SHA-256: `e13acce0fab463cc15494716824e38c3ddf2aeae5338d622178201fc1e81fa0d`

[Preview](previews/file-07.png)

| Object | Dimensions X/Y/Z | Origin X/Y/Z | Rotation XYZ degrees | Scale XYZ | Triangles | Materials |
| --- | --- | --- | --- | --- | ---: | --- |
| Cup marker | 0.440, 0.440, 0.012 | 0.000, 1.650, 0.132 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Cup |
| End rail | 3.000, 0.150, 0.400 | 0.000, -2.575, 0.220 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |
| End rail.001 | 3.000, 0.150, 0.400 | 0.000, 2.575, 0.220 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |
| Flag | 0.600, 0.035, 0.350 | 0.300, 1.650, 1.650 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 12 | Flag red |
| Flagpole | 0.035, 0.035, 1.750 | 0.000, 1.650, 1.000 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 12 | Golf ball |
| Golf ball | 0.260, 0.260, 0.260 | 0.200, -1.700, 0.255 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 528 | Golf ball |
| Green | 3.000, 5.000, 0.250 | 0.000, 0.000, 0.000 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Putting green |
| Obstacle | 1.620, 0.300, 0.450 | 0.000, 0.000, 0.350 | 0.000, -0.000, 0.000 | 1.350, 1.000, 1.000 | 188 | Modified golden obstacle |
| Side rail | 0.150, 5.300, 0.400 | -1.550, 0.000, 0.220 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |
| Side rail.001 | 0.150, 5.300, 0.400 | 1.550, 0.000, 0.220 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |

### Materials

| Material | Base color RGBA | Metallic | Roughness | Image bindings |
| --- | --- | ---: | ---: | --- |
| Cup | 0.015, 0.022, 0.018, 1.000 | 0.0 | 0.6499999761581421 | None |
| Flag red | 0.800, 0.035, 0.025, 1.000 | 0.0 | 0.6499999761581421 | None |
| Golf ball | 0.950, 0.920, 0.790, 1.000 | 0.0 | 0.30000001192092896 | None |
| Modified golden obstacle | 0.950, 0.500, 0.055, 1.000 | 0.0 | 0.6499999761581421 | None |
| Putting green | 0.060, 0.380, 0.160, 1.000 | 0.0 | 0.6499999761581421 | None |
| Warm wood rails | 0.460, 0.220, 0.070, 1.000 | 0.0 | 0.6499999761581421 | None |

### Textures

| Image | Dimensions | Channels | Packed bytes |
| --- | --- | ---: | ---: |
| No image textures | — | — | — |

Animation actions: None.

## asset-production/test-output/test-20261220-175518-d848d850/test-source.glb

SHA-256: `7262cd51e59302fff4fb2e685d834e1a07100de48dd78a00009bd0250b96c737`

[Preview](previews/file-08.png)

| Object | Dimensions X/Y/Z | Origin X/Y/Z | Rotation XYZ degrees | Scale XYZ | Triangles | Materials |
| --- | --- | --- | --- | --- | ---: | --- |
| Cup marker | 0.440, 0.440, 0.012 | 0.000, 1.650, 0.132 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Cup |
| End rail | 3.000, 0.150, 0.400 | 0.000, -2.575, 0.220 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |
| End rail.001 | 3.000, 0.150, 0.400 | 0.000, 2.575, 0.220 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |
| Flag | 0.600, 0.035, 0.350 | 0.300, 1.650, 1.650 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 12 | Flag red |
| Flagpole | 0.035, 0.035, 1.750 | 0.000, 1.650, 1.000 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 12 | Golf ball |
| Golf ball | 0.260, 0.260, 0.260 | 0.200, -1.700, 0.255 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 528 | Golf ball |
| Green | 3.000, 5.000, 0.250 | 0.000, 0.000, 0.000 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Putting green |
| Obstacle | 1.200, 0.300, 0.450 | 0.000, 0.000, 0.350 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |
| Side rail | 0.150, 5.300, 0.400 | -1.550, 0.000, 0.220 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |
| Side rail.001 | 0.150, 5.300, 0.400 | 1.550, 0.000, 0.220 | 0.000, -0.000, 0.000 | 1.000, 1.000, 1.000 | 188 | Warm wood rails |

### Materials

| Material | Base color RGBA | Metallic | Roughness | Image bindings |
| --- | --- | ---: | ---: | --- |
| Cup | 0.015, 0.022, 0.018, 1.000 | 0.0 | 0.6499999761581421 | None |
| Flag red | 0.800, 0.035, 0.025, 1.000 | 0.0 | 0.6499999761581421 | None |
| Golf ball | 0.950, 0.920, 0.790, 1.000 | 0.0 | 0.30000001192092896 | None |
| Putting green | 0.060, 0.380, 0.160, 1.000 | 0.0 | 0.6499999761581421 | None |
| Warm wood rails | 0.460, 0.220, 0.070, 1.000 | 0.0 | 0.6499999761581421 | None |

### Textures

| Image | Dimensions | Channels | Packed bytes |
| --- | --- | ---: | ---: |
| No image textures | — | — | — |

Animation actions: None.

## dist/homestead-final-transformed.glb

SHA-256: `5a75e29aa42a45870be8f72b14218422c9f2f5d1f3821387691fdf8fbff4901b`

[Preview](previews/file-00.png)

| Object | Dimensions X/Y/Z | Origin X/Y/Z | Rotation XYZ degrees | Scale XYZ | Triangles | Materials |
| --- | --- | --- | --- | --- | ---: | --- |
| Big_Fan | 3.641, 3.698, 10.297 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1802 | Plants_Grass_Fan_Material |
| Bonfire | 2.336, 2.345, 1.435 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1053 | Bonfire_Well_Material |
| Cut_Tree | 8.581, 21.475, 0.954 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 792 | Tree_Fence_Sand_Material |
| Farm_House | 9.896, 14.068, 9.955 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 528 | Farm_House_Material |
| Fence | 54.505, 45.931, 1.138 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 774 | Tree_Fence_Sand_Material |
| Grass | 19.144, 4.328, 0.567 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1768 | Plants_Grass_Fan_Material |
| Ground.001 | 269.057, 239.249, 0.115 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 876 | Ground_Material |
| Hen | 0.724, 3.482, 0.691 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 7480 | Bonfire_Well_Material |
| Hen_House | 2.708, 4.697, 3.268 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1130 | Tent_Hen_House_Material |
| Horse | 2.515, 8.006, 3.962 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 10052 | Horse_Material |
| House | 9.450, 16.138, 7.050 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 3824 | House_Material |
| House_Part | 9.932, 15.485, 7.798 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 106 | Ground_Material |
| Lamp | 0.365, 0.365, 0.602 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 848 | Tent_Hen_House_Material |
| Out_Door | 2.337, 2.651, 1.049 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 160 | Tree_Fence_Sand_Material |
| Pant_Shirt_Hang | 0.137, 4.419, 1.998 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 548 | Tree_Fence_Sand_Material |
| Part | 2.732, 4.600, 1.952 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 2664 | Tent_Hen_House_Material |
| Pitch_Fork | 2.191, 1.895, 2.744 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 3616 | Tent_Hen_House_Material |
| Plant_Sand | 7.829, 8.611, 0.361 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 424 | Ground_Material |
| Plants | 7.001, 8.072, 2.032 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 45540 | Plants_Grass_Fan_Material |
| Road | 270.004, 23.551, 0.000 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 18 | Ground_Material |
| Sand_Stone | 8.207, 13.979, 0.855 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 536 | Tree_Fence_Sand_Material |
| Shovel4 | 2.195, 10.335, 1.500 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 3036 | Bonfire_Well_Material |
| Tent | 5.861, 28.604, 2.994 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 2984 | Tent_Hen_House_Material |
| Tree | 53.135, 63.778, 6.046 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 3264 | Tree_Fence_Sand_Material |
| Tree6 | 2.735, 2.601, 5.066 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 128 | Tree_Fence_Sand_Material |
| Trolley | 12.685, 6.518, 0.866 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1520 | Bonfire_Well_Material |
| Washroom | 1.840, 1.547, 3.112 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 832 | Tree_Fence_Sand_Material |
| Water_Basket | 0.554, 0.574, 0.520 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 404 | Tree_Fence_Sand_Material |
| Water_Shower | 0.618, 1.264, 0.952 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 524 | Bonfire_Well_Material |
| Well | 2.337, 2.345, 2.492 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 3712 | Bonfire_Well_Material |
| Wood | 1.300, 2.609, 0.507 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 108 | Tree_Fence_Sand_Material |
| green | 262.594, 190.370, 26.287 | 0.000, 0.000, 0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1408 | Material.001 |
| tree | 187.403, 138.227, 5.925 | 0.000, 0.000, 0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 8160 | Tree_Fence_Sand_Material |

### Materials

| Material | Base color RGBA | Metallic | Roughness | Image bindings |
| --- | --- | ---: | ---: | --- |
| Bonfire_Well_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Bonfire_Well_Material_BaseColor |
| Farm_House_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Farm_House_Material_BaseColor |
| Ground_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Ground_Material_BaseColor |
| Horse_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Horse_Material_BaseColor |
| House_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_House_Material_BaseColor |
| Material.001 | 0.282, 0.507, 0.143, 1.000 | 0.0 | 0.5 | None |
| Plants_Grass_Fan_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Plants_Grass_Fan_Material_BaseColor |
| Tent_Hen_House_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Tent_Hen_House_Material_BaseColor |
| Tree_Fence_Sand_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Tree_Fence_Sand_Material_BaseColor |

### Textures

| Image | Dimensions | Channels | Packed bytes |
| --- | --- | ---: | ---: |
| 01-Environment_FBX_Bonfire_Well_Material_BaseColor | [1024, 1024] | 4 | 17410 |
| 01-Environment_FBX_Farm_House_Material_BaseColor | [1024, 1024] | 4 | 28902 |
| 01-Environment_FBX_Ground_Material_BaseColor | [1024, 1024] | 4 | 47608 |
| 01-Environment_FBX_Horse_Material_BaseColor | [1024, 1024] | 4 | 38530 |
| 01-Environment_FBX_House_Material_BaseColor | [1024, 1024] | 4 | 19740 |
| 01-Environment_FBX_Plants_Grass_Fan_Material_BaseColor | [1024, 1024] | 4 | 14312 |
| 01-Environment_FBX_Tent_Hen_House_Material_BaseColor | [1024, 1024] | 4 | 21614 |
| 01-Environment_FBX_Tree_Fence_Sand_Material_BaseColor | [1024, 1024] | 4 | 11618 |

Animation actions: None.

## dist/homestead-final.glb

SHA-256: `58cba51cc419411c75004794eba83ea71fc1a9805c08f09381539acaf6802470`

[Preview](previews/file-10.png)

| Object | Dimensions X/Y/Z | Origin X/Y/Z | Rotation XYZ degrees | Scale XYZ | Triangles | Materials |
| --- | --- | --- | --- | --- | ---: | --- |
| Big_Fan | 3.640, 3.697, 10.297 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1802 | Plants_Grass_Fan_Material |
| Bonfire | 2.336, 2.345, 1.435 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1072 | Bonfire_Well_Material |
| Cut_Tree | 8.580, 21.475, 0.954 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 792 | Tree_Fence_Sand_Material |
| Farm_House | 9.897, 14.068, 9.954 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 528 | Farm_House_Material |
| Fence | 54.505, 45.930, 1.139 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 774 | Tree_Fence_Sand_Material |
| Grass | 19.144, 4.328, 0.566 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1768 | Plants_Grass_Fan_Material |
| Ground.001 | 269.057, 239.250, 0.113 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 876 | Ground_Material |
| Hen | 0.724, 3.482, 0.691 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 7480 | Bonfire_Well_Material |
| Hen_House | 2.708, 4.697, 3.268 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1130 | Tent_Hen_House_Material |
| Horse | 2.515, 8.006, 3.962 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 10052 | Horse_Material |
| House | 9.450, 16.138, 7.050 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 3824 | House_Material |
| House_Part | 9.932, 15.485, 7.798 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 106 | Ground_Material |
| Lamp | 0.365, 0.365, 0.602 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 848 | Tent_Hen_House_Material |
| Out_Door | 2.337, 2.651, 1.049 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 160 | Tree_Fence_Sand_Material |
| Pant_Shirt_Hang | 0.137, 4.419, 1.998 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 548 | Tree_Fence_Sand_Material |
| Part | 2.732, 4.600, 1.952 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 2664 | Tent_Hen_House_Material |
| Pitch_Fork | 2.191, 1.895, 2.744 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 3616 | Tent_Hen_House_Material |
| Plant_Sand | 7.830, 8.611, 0.361 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 424 | Ground_Material |
| Plants | 7.001, 8.072, 2.032 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 45540 | Plants_Grass_Fan_Material |
| Road | 270.004, 23.549, 0.000 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 18 | Ground_Material |
| Sand_Stone | 8.207, 13.979, 0.855 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 536 | Tree_Fence_Sand_Material |
| Shovel4 | 2.195, 10.335, 1.500 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 3036 | Bonfire_Well_Material |
| Tent | 5.861, 28.604, 2.993 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 2984 | Tent_Hen_House_Material |
| Tree | 53.136, 63.778, 6.045 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 3264 | Tree_Fence_Sand_Material |
| Tree6 | 2.735, 2.602, 5.066 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 128 | Tree_Fence_Sand_Material |
| Trolley | 12.685, 6.518, 0.867 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1520 | Bonfire_Well_Material |
| Washroom | 1.840, 1.547, 3.112 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 832 | Tree_Fence_Sand_Material |
| Water_Basket | 0.554, 0.574, 0.520 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 404 | Tree_Fence_Sand_Material |
| Water_Shower | 0.618, 1.264, 0.952 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 524 | Bonfire_Well_Material |
| Well | 2.337, 2.345, 2.492 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 3712 | Bonfire_Well_Material |
| Wood | 1.300, 2.609, 0.507 | 0.000, -0.000, -0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 108 | Tree_Fence_Sand_Material |
| green | 262.594, 190.366, 26.293 | 0.000, 0.000, 0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1408 | Material.001 |
| tree | 187.403, 138.231, 5.921 | 0.000, 0.000, 0.000 | 90.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 8160 | Tree_Fence_Sand_Material |

### Materials

| Material | Base color RGBA | Metallic | Roughness | Image bindings |
| --- | --- | ---: | ---: | --- |
| Bonfire_Well_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Bonfire_Well_Material_BaseColor |
| Farm_House_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Farm_House_Material_BaseColor |
| Ground_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Ground_Material_BaseColor |
| Horse_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Horse_Material_BaseColor |
| House_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_House_Material_BaseColor |
| Material.001 | 0.282, 0.507, 0.143, 1.000 | 0.0 | 0.5 | None |
| Plants_Grass_Fan_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Plants_Grass_Fan_Material_BaseColor |
| Tent_Hen_House_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Tent_Hen_House_Material_BaseColor |
| Tree_Fence_Sand_Material | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.5527864098548889 | 01-Environment_FBX_Tree_Fence_Sand_Material_BaseColor |

### Textures

| Image | Dimensions | Channels | Packed bytes |
| --- | --- | ---: | ---: |
| 01-Environment_FBX_Bonfire_Well_Material_BaseColor | [2048, 2048] | 4 | 61951 |
| 01-Environment_FBX_Farm_House_Material_BaseColor | [2048, 2048] | 4 | 7047898 |
| 01-Environment_FBX_Ground_Material_BaseColor | [2048, 2048] | 4 | 1395083 |
| 01-Environment_FBX_Horse_Material_BaseColor | [2048, 2048] | 4 | 119956 |
| 01-Environment_FBX_House_Material_BaseColor | [2048, 2048] | 4 | 85357 |
| 01-Environment_FBX_Plants_Grass_Fan_Material_BaseColor | [2048, 2048] | 4 | 57937 |
| 01-Environment_FBX_Tent_Hen_House_Material_BaseColor | [2048, 2048] | 4 | 80033 |
| 01-Environment_FBX_Tree_Fence_Sand_Material_BaseColor | [2048, 2048] | 4 | 61476 |

Animation actions: None.

## dist/homestead.glb

SHA-256: `637d2aef0205048d5c680ec57647685c5e696b6b001d1cebad1a07cf7c98840c`

[Preview](previews/file-11.png)

| Object | Dimensions X/Y/Z | Origin X/Y/Z | Rotation XYZ degrees | Scale XYZ | Triangles | Materials |
| --- | --- | --- | --- | --- | ---: | --- |
| Building_Barn_Big_01_SimpleFarm_0 | 23.877, 25.293, 16.368 | 29.180, 22.073, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 802 | SimpleFarm.001 |
| Building_Barn_Small_03_SimpleFarm_0 | 16.084, 12.076, 15.977 | 25.180, 42.073, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 658 | SimpleFarm.001 |
| Building_Cottage_03_SimpleFarm_0 | 15.400, 15.250, 13.296 | 19.180, -17.890, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 668 | SimpleFarm.001 |
| Building_Farm_House_03_SimpleFarm_0 | 17.948, 20.977, 17.154 | 19.180, -39.772, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 982 | SimpleFarm.001 |
| Building_Outhouse_SimpleFarm_0 | 3.655, 2.598, 5.274 | 36.680, -3.522, 0.000 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 144 | SimpleFarm.001 |
| Building_Shed_01_SimpleFarm_0 | 22.791, 11.284, 7.833 | -9.820, -45.927, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 156 | SimpleFarm.001 |
| Building_Windmill_SimpleFarm_0 | 8.746, 9.108, 23.999 | 33.534, -29.212, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 540 | SimpleFarm.001 |
| Crop_Cutter_SimpleFarm_0 | 1.248, 9.066, 1.081 | -11.642, 3.073, 1.718 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 200 | SimpleFarm.001 |
| Crop_Tube_SimpleFarm_0 | 5.342, 5.705, 2.776 | -16.257, 3.073, 3.660 | 0.000, -0.000, -137.365 | 0.010, 0.010, 0.010 | 148 | SimpleFarm.001 |
| Digger_Attachment_Base_1_SimpleFarm_0 | 2.074, 2.633, 1.221 | -18.004, -29.480, 2.426 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 104 | SimpleFarm.001 |
| Digger_Attachment_Base_SimpleFarm_0 | 2.074, 2.633, 1.221 | 14.014, 28.603, 2.351 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 104 | SimpleFarm.001 |
| Digger_Attachment_Bucket_1_SimpleFarm_0 | 3.048, 1.648, 1.121 | -19.035, -25.595, 0.839 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 54 | SimpleFarm.001 |
| Digger_Attachment_Bucket_SimpleFarm_0 | 3.048, 1.648, 1.121 | 12.983, 32.488, 0.764 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 54 | SimpleFarm.001 |
| Digger_Attachment_Mid_1_SimpleFarm_0 | 2.070, 1.974, 3.074 | -19.039, -27.281, 3.172 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 160 | SimpleFarm.001 |
| Digger_Attachment_Mid_SimpleFarm_0 | 2.070, 1.974, 3.074 | 12.979, 30.802, 3.097 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 160 | SimpleFarm.001 |
| Env_Crop_Cabbage_1_SimpleFarm_0 | 10.000, 10.000, 0.433 | -20.820, 38.073, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 534 | SimpleFarm.001 |
| Env_Crop_Cabbage_SimpleFarm_0 | 10.000, 10.000, 0.433 | -30.820, 38.073, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 534 | SimpleFarm.001 |
| Env_Crop_Carrot_1_SimpleFarm_0 | 10.000, 10.000, 1.016 | -10.820, 38.073, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 684 | SimpleFarm.001 |
| Env_Crop_Carrot_SimpleFarm_0 | 10.000, 10.000, 1.016 | -0.820, 38.073, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 684 | SimpleFarm.001 |
| Env_Crop_Corn_Mature_1_SimpleFarm_0 | 10.000, 10.000, 4.792 | -10.820, 28.073, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 2972 | SimpleFarm.001 |
| Env_Crop_Corn_Mature_2_SimpleFarm_0 | 10.000, 10.000, 4.792 | -20.820, 28.073, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 2972 | SimpleFarm.001 |
| Env_Crop_Corn_Mature_SimpleFarm_0 | 10.000, 10.000, 4.792 | -0.820, 28.073, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 2972 | SimpleFarm.001 |
| Env_Crop_Corn_Young_SimpleFarm_0 | 10.000, 10.000, 3.784 | -30.820, 28.073, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 2252 | SimpleFarm.001 |
| Env_Crop_Maze_1_SimpleFarm_0 | 10.000, 10.000, 3.784 | -20.820, 18.073, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 2252 | SimpleFarm.001 |
| Env_Crop_Maze_2_SimpleFarm_0 | 10.000, 10.000, 3.784 | -30.820, 18.073, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 2252 | SimpleFarm.001 |
| Env_Crop_Maze_SimpleFarm_0 | 10.000, 10.000, 3.784 | -10.820, 18.073, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 2252 | SimpleFarm.001 |
| Env_Crop_Seedling_1_SimpleFarm_0 | 30.000, 9.989, 0.433 | 19.180, -1.927, 0.000 | 0.000, -0.000, 0.000 | 0.030, 0.010, 0.010 | 170 | SimpleFarm.001 |
| Env_Crop_Seedling_SimpleFarm_0 | 20.000, 9.989, 0.433 | -10.820, -1.927, 0.000 | 0.000, -0.000, 0.000 | 0.020, 0.010, 0.010 | 170 | SimpleFarm.001 |
| Env_Dirt_1_SimpleFarm_0 | 30.000, 40.000, 0.000 | 19.180, 8.073, 0.000 | 0.000, -0.000, 0.000 | 0.030, 0.040, 0.010 | 2 | SimpleFarm.001 |
| Env_Dirt_2_SimpleFarm_0 | 32.000, 20.000, 0.000 | -30.820, -51.927, 0.000 | 0.000, -0.000, 0.000 | 0.032, 0.020, 0.010 | 2 | SimpleFarm.001 |
| Env_Dirt_Plough_1_SimpleFarm_0 | 20.000, 10.000, 0.294 | -30.820, -1.927, 0.000 | 0.000, -0.000, 0.000 | 0.020, 0.010, 0.010 | 34 | SimpleFarm.001 |
| Env_Dirt_Plough_2_SimpleFarm_0 | 10.000, 10.000, 0.294 | -0.820, 18.073, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 34 | SimpleFarm.001 |
| Env_Dirt_Plough_SimpleFarm_0 | 40.000, 10.000, 0.294 | -30.820, 8.073, 0.000 | 0.000, -0.000, 0.000 | 0.040, 0.010, 0.010 | 34 | SimpleFarm.001 |
| Env_Dirt_Road_Corner_1_SimpleFarm_0 | 10.000, 10.000, 0.160 | 9.180, -1.927, 0.000 | 0.000, -0.000, -180.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Env_Dirt_Road_Corner_2_SimpleFarm_0 | 10.000, 10.000, 0.160 | 9.180, -11.927, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Env_Dirt_Road_Corner_SimpleFarm_0 | 10.000, 10.000, 0.160 | -0.820, -31.927, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Env_Dirt_Road_End_SimpleFarm_0 | 10.000, 10.000, 0.160 | 9.180, 38.073, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 80 | SimpleFarm.001 |
| Env_Dirt_Road_Straight_1_SimpleFarm_0 | 10.000, 10.000, 0.160 | -0.820, -21.927, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.005, 0.010 | 102 | SimpleFarm.001 |
| Env_Dirt_Road_Straight_2_SimpleFarm_0 | 10.000, 20.000, 0.160 | 9.180, -1.927, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 102 | SimpleFarm.001 |
| Env_Dirt_Road_Straight_3_SimpleFarm_0 | 10.000, 20.000, 0.160 | 9.180, 18.073, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 102 | SimpleFarm.001 |
| Env_Dirt_Road_Straight_SimpleFarm_0 | 30.000, 10.000, 0.160 | -30.820, -21.927, 0.000 | 0.000, -0.000, -90.000 | 0.010, 0.015, 0.010 | 102 | SimpleFarm.001 |
| Env_Dirt_SimpleFarm_0 | 30.000, 20.000, 0.000 | -30.820, -21.927, 0.000 | 0.000, -0.000, 0.000 | 0.030, 0.020, 0.010 | 2 | SimpleFarm.001 |
| Env_Grass_1_SimpleFarm_0 | 8.000, 20.000, 0.000 | 1.180, -51.927, 0.000 | 0.000, -0.000, 0.000 | 0.008, 0.020, 0.010 | 2 | SimpleFarm.001 |
| Env_Grass_1_SimpleFarm_0.001 | 5.000, 45.000, 0.000 | -55.820, -16.927, 0.000 | 0.000, -0.000, 0.000 | 0.005, 0.045, 0.010 | 2 | SimpleFarm.001 |
| Env_Grass_2_SimpleFarm_0 | 5.000, 20.000, 0.000 | -55.820, -56.927, 0.000 | 0.000, -0.000, 0.000 | 0.005, 0.020, 0.010 | 2 | SimpleFarm.001 |
| Env_Grass_SimpleFarm_0 | 30.000, 50.000, 0.000 | 9.180, -51.927, 0.000 | 0.000, -0.000, 0.000 | 0.030, 0.050, 0.010 | 2 | SimpleFarm.001 |
| Env_Plant_Cabbage_SimpleFarm_0 | 0.931, 0.875, 0.421 | -20.640, 15.063, 0.220 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 18 | SimpleFarm.001 |
| Env_Plant_Carrot_SimpleFarm_0 | 0.342, 0.342, 1.175 | -19.170, 15.063, 0.220 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 36 | SimpleFarm.001 |
| Env_Plant_Corn_Mature_SimpleFarm_0 | 1.165, 1.165, 4.792 | -16.160, 15.063, 0.200 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 66 | SimpleFarm.001 |
| Env_Plant_Maze_SimpleFarm_0 | 1.367, 1.367, 3.784 | -17.490, 15.063, 0.200 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 50 | SimpleFarm.001 |
| Env_Plant_Seedling_SimpleFarm_0 | 0.362, 0.327, 0.255 | -22.070, 15.063, 0.220 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 10 | SimpleFarm.001 |
| Gate_01_1_SimpleFarm_0 | 2.401, 1.777, 2.382 | -30.820, -49.692, 1.191 | 0.000, -0.000, -56.119 | 0.010, 0.010, 0.010 | 44 | SimpleFarm.001 |
| Gate_01_SimpleFarm_0 | 0.404, 2.655, 2.382 | -15.692, -12.927, 1.191 | 0.000, -0.000, -0.932 | 0.010, 0.010, 0.010 | 44 | SimpleFarm.001 |
| Gate_02_1_SimpleFarm_0 | 2.414, 1.826, 2.382 | -30.820, -44.122, 1.191 | 0.000, -0.000, 55.304 | 0.010, 0.010, 0.010 | 44 | SimpleFarm.001 |
| Gate_02_SimpleFarm_0 | 2.686, 0.361, 2.382 | -10.121, -12.927, 1.191 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 44 | SimpleFarm.001 |
| Hay_Collector_SimpleFarm_0 | 3.109, 0.719, 0.622 | 3.825, -14.802, 0.638 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 200 | SimpleFarm.001 |
| Hay_Cutter_SimpleFarm_0 | 1.248, 9.066, 1.081 | -0.748, 22.836, 1.718 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 200 | SimpleFarm.001 |
| Hay_Tube_SimpleFarm_0 | 0.507, 5.586, 0.722 | 3.681, 21.233, 4.367 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 56 | SimpleFarm.001 |
| Plane_GrassFarm_0 | 111.886, 110.100, 6.746 | -2.837, -4.328, -0.020 | 0.000, -0.000, 0.000 | 0.549, 0.637, 0.010 | 480 | GrassFarm.001 |
| Plow_Hook_01_SimpleFarm_0 | 3.175, 2.487, 2.168 | 3.115, 11.154, 1.675 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 336 | SimpleFarm.001 |
| Plow_Hook_02_SimpleFarm_0 | 3.175, 2.487, 2.168 | 0.914, 11.154, 1.675 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 336 | SimpleFarm.001 |
| Plow_Hook_03_SimpleFarm_0 | 3.175, 2.487, 2.168 | -1.287, 11.154, 1.675 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 336 | SimpleFarm.001 |
| Plow_Hook_04_SimpleFarm_0 | 3.175, 2.487, 2.168 | -3.488, 11.154, 1.675 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 336 | SimpleFarm.001 |
| Plow_Hook_05_SimpleFarm_0 | 3.175, 2.487, 2.168 | -5.689, 11.154, 1.675 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 336 | SimpleFarm.001 |
| Plow_Wheel_Brace_SimpleFarm_0 | 1.454, 1.366, 1.187 | 3.593, 11.163, 1.837 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Chicken_Coop_02_SimpleFarm_0 | 5.331, 5.103, 5.883 | -10.822, -5.927, 0.000 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 212 | SimpleFarm.001 |
| Prop_Chicken_Coop_03_SimpleFarm_0 | 5.331, 4.073, 5.883 | -10.525, -11.333, 0.000 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 168 | SimpleFarm.001 |
| Prop_Chicken_Feed_1_SimpleFarm_0 | 1.311, 1.311, 0.540 | -12.351, -7.286, 0.000 | 0.000, -0.000, -180.000 | 0.010, 0.010, 0.010 | 50 | SimpleFarm.001 |
| Prop_Chicken_Feed_SimpleFarm_0 | 1.311, 1.311, 0.540 | -12.083, -12.079, 0.000 | 0.000, -0.000, -180.000 | 0.010, 0.010, 0.010 | 50 | SimpleFarm.001 |
| Prop_Fence_Brown_10_SimpleFarm_0 | 0.361, 10.180, 2.382 | -30.820, 28.073, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_11_SimpleFarm_0 | 0.361, 10.180, 2.382 | -30.820, 38.073, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_12_SimpleFarm_0 | 10.180, 0.361, 2.382 | -30.820, 48.073, 0.000 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_13_SimpleFarm_0 | 10.180, 0.361, 2.382 | -20.820, 48.073, 0.000 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_14_SimpleFarm_0 | 10.180, 0.361, 2.382 | -10.820, 48.073, 0.000 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_15_SimpleFarm_0 | 10.180, 0.361, 2.382 | 9.180, 48.073, 0.000 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_16_SimpleFarm_0 | 10.180, 0.361, 2.382 | 19.180, 48.073, 0.000 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_17_SimpleFarm_0 | 10.180, 0.361, 2.382 | -0.820, 48.073, 0.000 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_18_SimpleFarm_0 | 10.180, 0.361, 2.382 | 19.180, -51.927, 0.000 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_19_SimpleFarm_0 | 10.180, 0.361, 2.382 | 29.180, -51.927, 0.000 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_1_SimpleFarm_0 | 0.361, 10.180, 2.382 | -30.820, -1.927, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_20_SimpleFarm_0 | 10.180, 0.361, 2.382 | 39.180, -51.927, 0.000 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_21_SimpleFarm_0 | 0.361, 10.180, 2.382 | 39.180, -41.927, 0.000 | 0.000, -0.000, -180.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_22_SimpleFarm_0 | 0.361, 10.180, 2.382 | 39.180, -31.927, 0.000 | 0.000, -0.000, -180.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_23_SimpleFarm_0 | 0.361, 10.180, 2.382 | 39.180, -21.927, 0.000 | 0.000, -0.000, -180.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_24_SimpleFarm_0 | 10.180, 0.361, 2.382 | 29.180, 48.073, 0.000 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_25_SimpleFarm_0 | 0.361, 10.180, 2.382 | 39.180, -11.927, 0.000 | 0.000, -0.000, -180.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_26_SimpleFarm_0 | 0.361, 10.180, 2.382 | 39.180, -1.927, 0.000 | 0.000, -0.000, -180.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_27_SimpleFarm_0 | 10.180, 0.361, 2.382 | 49.180, -1.927, 0.000 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_28_SimpleFarm_0 | 0.361, 10.180, 2.382 | 49.180, 8.073, 0.000 | 0.000, -0.000, -180.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_29_SimpleFarm_0 | 0.361, 10.180, 2.382 | 49.180, 18.073, 0.000 | 0.000, -0.000, -180.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_2_SimpleFarm_0 | 0.361, 10.180, 2.382 | -30.820, -11.927, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_30_SimpleFarm_0 | 0.361, 10.180, 2.382 | 49.180, 28.073, 0.000 | 0.000, -0.000, -180.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_31_SimpleFarm_0 | 0.361, 10.180, 2.382 | 49.180, 38.073, 0.000 | 0.000, -0.000, -180.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_3_SimpleFarm_0 | 0.361, 10.180, 2.382 | -30.820, -41.927, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_4_SimpleFarm_0 | 10.180, 0.361, 2.382 | -20.820, -51.927, 0.000 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_5_SimpleFarm_0 | 10.180, 0.361, 2.382 | -10.820, -51.927, 0.000 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_6_SimpleFarm_0 | 10.180, 0.361, 2.382 | -0.820, -51.927, 0.000 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_7_SimpleFarm_0 | 10.180, 0.361, 2.382 | 9.180, -51.927, 0.000 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_8_SimpleFarm_0 | 0.361, 10.180, 2.382 | -30.820, 8.073, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_9_SimpleFarm_0 | 0.361, 10.180, 2.382 | -30.820, 18.073, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_SimpleFarm_0 | 0.361, 10.180, 2.382 | -30.820, -21.927, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown__1__SimpleFarm_0 | 0.462, 10.183, 2.382 | -55.140, -31.477, 0.000 | 0.000, -0.000, 0.570 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown__2__SimpleFarm_0 | 0.462, 10.183, 2.382 | -55.820, 34.173, 0.000 | 0.000, -0.000, 0.570 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Gate_Brown_SimpleFarm_0 | 0.361, 10.180, 2.382 | -30.820, -51.927, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 66 | SimpleFarm.001 |
| Prop_Fence_Gate_White_SimpleFarm_0 | 10.180, 0.361, 2.382 | -17.926, -12.927, 0.000 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 66 | SimpleFarm.001 |
| Prop_Fence_Ranch_Sign_SimpleFarm_0 | 2.350, 10.180, 5.967 | -30.820, -31.927, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 150 | SimpleFarm.001 |
| Prop_Fence_White_1_SimpleFarm_0 | 0.361, 10.180, 2.382 | -17.926, -2.927, 0.000 | 0.000, -0.000, -180.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_White_2_SimpleFarm_0 | 10.180, 0.361, 2.382 | -7.926, -2.927, 0.000 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_White_SimpleFarm_0 | 0.361, 10.180, 2.382 | -7.926, -12.927, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Haybale_01_1_SimpleFarm_0 | 1.348, 2.000, 1.348 | -27.051, -16.512, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 36 | SimpleFarm.001 |
| Prop_Haybale_01_2_SimpleFarm_0 | 2.326, 2.396, 1.348 | -13.399, -17.369, 0.822 | 0.000, -0.000, -139.350 | 0.010, 0.010, 0.010 | 36 | SimpleFarm.001 |
| Prop_Haybale_01_3_SimpleFarm_0 | 2.326, 2.396, 1.348 | -14.506, -18.320, 0.822 | 0.000, -0.000, -139.350 | 0.010, 0.010, 0.010 | 36 | SimpleFarm.001 |
| Prop_Haybale_01_4_SimpleFarm_0 | 1.348, 2.000, 1.348 | -19.910, -18.840, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 36 | SimpleFarm.001 |
| Prop_Haybale_01_SimpleFarm_0 | 1.348, 2.000, 1.348 | -27.051, -49.640, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 36 | SimpleFarm.001 |
| Prop_Haybale_02_1_SimpleFarm_0 | 2.126, 2.000, 1.841 | -3.977, -3.225, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 60 | SimpleFarm.001 |
| Prop_Haybale_02_2_SimpleFarm_0 | 2.126, 2.000, 1.841 | 17.252, 46.112, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 60 | SimpleFarm.001 |
| Prop_Haybale_02_3_SimpleFarm_0 | 2.000, 2.126, 1.841 | 20.423, 28.667, -0.070 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 60 | SimpleFarm.001 |
| Prop_Haybale_02_4_SimpleFarm_0 | 2.000, 2.126, 1.841 | 23.235, 28.667, -0.070 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 60 | SimpleFarm.001 |
| Prop_Haybale_02_SimpleFarm_0 | 2.126, 2.000, 1.841 | -6.347, -3.225, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 60 | SimpleFarm.001 |
| Prop_Haybale_Stack_1_SimpleFarm_0 | 4.319, 4.119, 2.655 | 22.504, 34.035, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 360 | SimpleFarm.001 |
| Prop_Haybale_Stack_2_SimpleFarm_0 | 4.319, 4.119, 2.655 | 35.633, 30.249, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 360 | SimpleFarm.001 |
| Prop_Haybale_Stack_SimpleFarm_0 | 4.319, 4.119, 2.655 | -23.754, -49.325, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 360 | SimpleFarm.001 |
| Prop_Haypile_SimpleFarm_0 | 4.672, 4.046, 4.157 | 3.840, -48.311, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 54 | SimpleFarm.001 |
| Prop_Letter_Box1_SimpleFarm_0 | 0.919, 0.485, 0.568 | -30.837, -23.287, 0.381 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 40 | SimpleFarm.001 |
| Prop_Pig_Pen_1_SimpleFarm_0 | 12.000, 11.849, 3.930 | 44.154, 43.069, 0.000 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 514 | SimpleFarm.001 |
| Prop_Pig_Pen_SimpleFarm_0 | 12.000, 11.849, 3.930 | -24.170, -7.927, 0.000 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 514 | SimpleFarm.001 |
| Prop_PitchFork_01_SimpleFarm_0 | 0.538, 0.933, 3.489 | -8.621, -13.175, 1.352 | 76.376, -0.000, 0.000 | 0.010, 0.010, 0.010 | 100 | SimpleFarm.001 |
| Prop_PitchFork_02_SimpleFarm_0 | 0.538, 1.093, 3.511 | -9.264, -13.159, 1.417 | 76.376, -0.000, 0.000 | 0.010, 0.010, 0.010 | 116 | SimpleFarm.001 |
| Prop_ScareCrow_SimpleFarm_Scarecrow_0 | 1.165, 3.397, 3.626 | -26.500, 11.123, 0.243 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 322 | SimpleFarm_Scarecrow.001 |
| Prop_Tree_Apple_1_SimpleFarm_0 | 4.329, 4.722, 4.681 | 36.684, -22.316, -0.023 | 0.000, -0.000, 26.599 | 0.010, 0.010, 0.010 | 240 | SimpleFarm.001 |
| Prop_Tree_Apple_2_SimpleFarm_0 | 3.344, 4.119, 4.681 | 47.201, 14.809, -0.023 | 0.000, -0.000, 6.492 | 0.010, 0.010, 0.010 | 240 | SimpleFarm.001 |
| Prop_Tree_Apple_3_SimpleFarm_0 | 4.329, 4.722, 4.681 | 27.676, -10.331, -0.023 | 0.000, -0.000, 26.599 | 0.010, 0.010, 0.010 | 240 | SimpleFarm.001 |
| Prop_Tree_Apple_SimpleFarm_0 | 4.372, 4.740, 4.681 | 47.274, 10.482, -0.023 | 0.000, -0.000, -27.821 | 0.010, 0.010, 0.010 | 240 | SimpleFarm.001 |
| Prop_Tree_Lemon_SimpleFarm_0 | 4.089, 4.602, 4.681 | 36.684, -13.508, -0.023 | 0.000, -0.000, 20.666 | 0.010, 0.010, 0.010 | 240 | SimpleFarm.001 |
| Prop_Tree_NoApples_SimpleFarm_0 | 3.605, 4.301, 4.681 | 30.880, -8.977, 0.000 | 0.000, -0.000, 16.440 | 0.010, 0.010, 0.010 | 132 | SimpleFarm.001 |
| Prop_Tree_NoLemons_SimpleFarm_0 | 2.667, 3.697, 4.681 | 26.190, -4.427, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 132 | SimpleFarm.001 |
| Prop_Tree_NoOranges_SimpleFarm_0 | 3.934, 4.460, 4.681 | 30.880, -4.427, 0.000 | 0.000, -0.000, -23.830 | 0.010, 0.010, 0.010 | 132 | SimpleFarm.001 |
| Prop_Tree_Orange_SimpleFarm_0 | 4.551, 4.798, 4.681 | 36.684, -17.807, -0.023 | 0.000, -0.000, -33.561 | 0.010, 0.010, 0.010 | 240 | SimpleFarm.001 |
| Prop_Trough_1_SimpleFarm_0 | 1.820, 5.145, 1.016 | -16.701, -6.036, 0.000 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 28 | SimpleFarm.001 |
| Prop_Trough_SimpleFarm_0 | 1.820, 5.145, 1.016 | -29.547, -33.548, 0.000 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 28 | SimpleFarm.001 |
| Prop_Water_Tower_SimpleFarm_0 | 7.172, 6.313, 12.531 | 35.478, -7.901, 0.000 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 238 | SimpleFarm.001 |
| Prop_Well_SimpleFarm_0 | 3.447, 2.942, 2.952 | 5.918, -36.038, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 246 | SimpleFarm.001 |
| Prop_Wheel_Barrow_01_1_SimpleFarm_0 | 2.727, 3.252, 1.590 | -7.833, -40.299, 0.000 | 0.000, -0.000, -33.930 | 0.006, 0.006, 0.006 | 192 | SimpleFarm.001 |
| Prop_Wheel_Barrow_01_SimpleFarm_0 | 2.386, 3.330, 1.590 | -18.995, -16.142, 0.000 | 0.000, -0.000, 24.800 | 0.006, 0.006, 0.006 | 192 | SimpleFarm.001 |
| Vehicle_Farm_Flatbed_02_SimpleFarm_0 | 8.286, 7.333, 2.625 | -10.433, -33.761, -0.019 | 0.000, -0.000, 125.100 | 0.010, 0.010, 0.010 | 614 | SimpleFarm.001 |
| Vehicle_Farm_Flatbed_03_SimpleFarm_0 | 8.398, 6.482, 2.625 | 19.311, -6.329, 0.000 | 0.000, -0.000, 114.800 | 0.010, 0.010, 0.010 | 614 | SimpleFarm.001 |
| Vehicle_Farm_Ute_01_SimpleFarm_0 | 3.500, 7.068, 2.537 | 16.902, 8.344, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 606 | SimpleFarm.001 |
| Vehicle_Farm_Ute_02_SimpleFarm_0 | 7.677, 7.202, 2.537 | -12.525, -16.607, 0.000 | 0.000, -0.000, -50.400 | 0.010, 0.010, 0.010 | 606 | SimpleFarm.001 |
| Vehicle_Farm_Ute_03_SimpleFarm_0 | 7.068, 3.500, 2.537 | -25.660, -26.827, 0.000 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 606 | SimpleFarm.001 |
| Vehicle_Harvester_01_SimpleFarm_0 | 11.118, 10.000, 4.945 | -17.817, 3.073, 0.000 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 734 | SimpleFarm.001 |
| Vehicle_Harvester_Hay_01_SimpleFarm_0 | 12.122, 10.000, 4.364 | 4.461, 22.836, 0.000 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 856 | SimpleFarm.001 |
| Vehicle_Haybaler_03_SimpleFarm_0 | 4.006, 11.679, 3.758 | 3.825, -11.738, 0.048 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 894 | SimpleFarm.001 |
| Vehicle_Plow_01_SimpleFarm_0 | 11.964, 0.781, 0.756 | -8.118, 11.154, 0.000 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 92 | SimpleFarm.001 |
| Vehicle_Tractor_01_SimpleFarm_0 | 7.030, 3.786, 4.036 | -8.118, 11.154, 0.000 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 884 | SimpleFarm.001 |
| Vehicle_Tractor_02_SimpleFarm_0 | 3.786, 7.030, 4.036 | -24.010, -40.734, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 920 | SimpleFarm.001 |
| Vehicle_Tractor_Classic_01_SimpleFarm_0 | 3.399, 7.016, 3.682 | 11.380, 43.884, 0.000 | 0.000, -0.000, -180.000 | 0.010, 0.010, 0.010 | 1108 | SimpleFarm.001 |
| Vehicle_Tractor_Classic_02_SimpleFarm_0 | 3.399, 7.016, 3.682 | -2.496, -35.910, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1108 | SimpleFarm.001 |
| Vehicle_Tractor_Digger_02_SimpleFarm_0 | 3.786, 7.030, 4.036 | -18.004, -30.204, 0.075 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 920 | SimpleFarm.001 |
| Vehicle_Tractor_Digger_03_SimpleFarm_0 | 3.786, 7.030, 4.036 | 14.014, 27.878, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 920 | SimpleFarm.001 |
| Vehicle_Tractor_New_01_SimpleFarm_0 | 6.650, 7.941, 4.038 | 5.245, -9.325, 0.048 | 0.000, -0.000, -28.393 | 0.010, 0.010, 0.010 | 830 | SimpleFarm.001 |
| Vehicle_Tractor_New_03_SimpleFarm_0 | 3.786, 6.980, 4.038 | -9.995, -45.125, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 830 | SimpleFarm.001 |
| Wheel_1_SimpleFarm_0 | 0.526, 0.882, 1.034 | -19.521, -15.004, 0.490 | 0.000, -0.000, 24.800 | 0.006, 0.006, 0.006 | 44 | SimpleFarm.001 |
| Wheel_2_SimpleFarm_0 | 0.638, 0.836, 1.034 | -7.133, -39.259, 0.490 | 0.000, -0.000, -33.930 | 0.006, 0.006, 0.006 | 44 | SimpleFarm.001 |
| Wheel_SimpleFarm_0 | 1.368, 0.407, 1.368 | 4.799, 10.168, 0.684 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_10_SimpleFarm_0 | 2.534, 0.784, 2.534 | -15.686, 4.923, 1.267 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_11_SimpleFarm_0 | 0.757, 1.924, 1.924 | -19.435, -28.302, 1.037 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_12_SimpleFarm_0 | 0.994, 0.884, 1.082 | -11.712, -14.172, 0.541 | 0.000, -0.000, -50.400 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_13_SimpleFarm_0 | 0.488, 1.423, 1.423 | 12.852, 41.842, 0.711 | 0.000, -0.000, -180.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_14_SimpleFarm_0 | 1.152, 0.951, 1.167 | -11.648, -36.272, 0.562 | 0.000, -0.000, 125.100 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_15_SimpleFarm_0 | 0.253, 1.082, 1.082 | 15.544, 10.523, 0.541 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_1_SimpleFarm_0 | 0.757, 1.924, 1.924 | -11.426, -43.351, 0.962 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_2_SimpleFarm_0 | 0.488, 1.423, 1.423 | -3.969, -33.867, 0.711 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_3_SimpleFarm_0 | 2.534, 0.754, 2.534 | 2.312, 21.019, 1.267 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_4_SimpleFarm_0 | 1.082, 0.253, 1.082 | -23.481, -25.469, 0.541 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_5_SimpleFarm_0 | 0.757, 1.924, 1.924 | -25.442, -38.832, 0.962 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_6_SimpleFarm_0 | 1.924, 0.757, 1.924 | -10.021, 9.723, 0.962 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_7_SimpleFarm_0 | 0.614, 1.640, 1.640 | 2.129, -17.048, 0.869 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_8_SimpleFarm_0 | 1.203, 0.801, 1.167 | 17.666, -8.583, 0.581 | 0.000, -0.000, 114.800 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_9_SimpleFarm_0 | 1.580, 2.052, 1.924 | 4.829, -7.085, 1.010 | 0.000, -0.000, -28.393 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_SimpleFarm_0 | 0.757, 1.924, 1.924 | 12.583, 29.781, 0.962 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_10_SimpleFarm_0 | 2.534, 0.784, 2.534 | -15.686, 1.224, 1.267 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_11_SimpleFarm_0 | 0.757, 1.924, 1.924 | -16.572, -28.302, 1.037 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_12_SimpleFarm_0 | 0.994, 0.884, 1.082 | -9.981, -16.264, 0.541 | 0.000, -0.000, -50.400 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_13_SimpleFarm_0 | 0.488, 1.423, 1.423 | 9.948, 41.842, 0.711 | 0.000, -0.000, -180.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_14_SimpleFarm_0 | 1.152, 0.951, 1.167 | -13.208, -34.053, 0.562 | 0.000, -0.000, 125.100 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_15_SimpleFarm_0 | 0.253, 1.082, 1.082 | 18.259, 10.523, 0.541 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_1_SimpleFarm_0 | 0.757, 1.924, 1.924 | -8.564, -43.351, 0.962 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_2_SimpleFarm_0 | 0.488, 1.423, 1.423 | -1.065, -33.867, 0.711 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_3_SimpleFarm_0 | 2.534, 0.754, 2.534 | 2.312, 24.653, 1.267 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_4_SimpleFarm_0 | 1.082, 0.253, 1.082 | -23.481, -28.184, 0.541 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_5_SimpleFarm_0 | 0.757, 1.924, 1.924 | -22.579, -38.832, 0.962 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_6_SimpleFarm_0 | 1.924, 0.757, 1.924 | -10.021, 12.586, 0.962 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_7_SimpleFarm_0 | 0.614, 1.640, 1.640 | 5.521, -17.048, 0.869 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_8_SimpleFarm_0 | 1.203, 0.801, 1.167 | 16.529, -6.121, 0.581 | 0.000, -0.000, 114.800 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_9_SimpleFarm_0 | 1.580, 2.052, 1.924 | 7.347, -8.446, 1.010 | 0.000, -0.000, -28.393 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_SimpleFarm_0 | 0.757, 1.924, 1.924 | 15.445, 29.781, 0.962 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_10_SimpleFarm_0 | 2.219, 0.833, 2.219 | -20.237, 5.170, 1.110 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_11_SimpleFarm_0 | 0.747, 2.511, 2.511 | -19.649, -32.106, 1.331 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_12_SimpleFarm_0 | 0.994, 0.884, 1.082 | -15.122, -16.993, 0.541 | 0.000, -0.000, -50.400 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_13_SimpleFarm_0 | 0.747, 2.511, 2.511 | 13.046, 46.032, 1.256 | 0.000, -0.000, -180.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_14_SimpleFarm_0 | 1.152, 0.951, 1.167 | -7.833, -33.590, 0.562 | 0.000, -0.000, 125.100 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_15_SimpleFarm_0 | 0.253, 1.082, 1.082 | 15.544, 6.097, 0.541 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_1_SimpleFarm_0 | 0.747, 2.511, 2.511 | -11.640, -47.156, 1.256 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_2_SimpleFarm_0 | 0.747, 2.511, 2.511 | -4.162, -38.057, 1.256 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_3_SimpleFarm_0 | 2.219, 0.739, 2.219 | 6.863, 20.969, 1.110 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_4_SimpleFarm_0 | 1.082, 0.253, 1.082 | -27.907, -25.469, 0.541 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_5_SimpleFarm_0 | 0.747, 2.511, 2.511 | -25.656, -42.636, 1.256 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_6_SimpleFarm_0 | 2.511, 0.747, 2.511 | -6.216, 9.509, 1.256 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_7_SimpleFarm_0 | 0.614, 1.640, 1.640 | 2.129, -18.869, 0.869 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_8_SimpleFarm_0 | 1.203, 0.801, 1.167 | 21.900, -6.627, 0.581 | 0.000, -0.000, 114.800 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_9_SimpleFarm_0 | 1.851, 2.564, 2.511 | 2.832, -10.329, 1.304 | 0.000, -0.000, -28.393 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_SimpleFarm_0 | 0.747, 2.511, 2.511 | 12.369, 25.977, 1.256 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_10_SimpleFarm_0 | 2.219, 0.833, 2.219 | -20.237, 0.977, 1.110 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_11_SimpleFarm_0 | 0.747, 2.511, 2.511 | -16.358, -32.106, 1.331 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_12_SimpleFarm_0 | 0.994, 0.884, 1.082 | -13.391, -19.086, 0.541 | 0.000, -0.000, -50.400 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_13_SimpleFarm_0 | 0.747, 2.511, 2.511 | 9.755, 46.032, 1.256 | 0.000, -0.000, -180.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_14_SimpleFarm_0 | 1.152, 0.951, 1.167 | -9.392, -31.371, 0.562 | 0.000, -0.000, 125.100 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_15_SimpleFarm_0 | 0.253, 1.082, 1.082 | 18.259, 6.097, 0.541 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_1_SimpleFarm_0 | 0.747, 2.511, 2.511 | -8.349, -47.156, 1.256 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_2_SimpleFarm_0 | 0.747, 2.511, 2.511 | -0.872, -38.057, 1.256 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_3_SimpleFarm_0 | 2.219, 0.739, 2.219 | 6.863, 24.703, 1.110 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_4_SimpleFarm_0 | 1.082, 0.253, 1.082 | -27.907, -28.184, 0.541 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_5_SimpleFarm_0 | 0.747, 2.511, 2.511 | -22.365, -42.636, 1.256 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_6_SimpleFarm_0 | 2.511, 0.747, 2.511 | -6.216, 12.800, 1.256 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_7_SimpleFarm_0 | 0.614, 1.640, 1.640 | 5.521, -18.869, 0.869 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_8_SimpleFarm_0 | 1.203, 0.801, 1.167 | 20.762, -4.164, 0.581 | 0.000, -0.000, 114.800 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_9_SimpleFarm_0 | 1.851, 2.564, 2.511 | 5.726, -11.894, 1.304 | 0.000, -0.000, -28.393 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_SimpleFarm_0 | 0.747, 2.511, 2.511 | 15.659, 25.977, 1.256 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Windmil_Top_SimpleFarm_0 | 8.138, 9.035, 4.945 | 33.534, -29.212, 24.846 | 0.000, 2.350, 40.330 | 0.010, 0.010, 0.010 | 116 | SimpleFarm.001 |
| Windmill_Blades_SimpleFarm_0 | 12.250, 11.172, 12.995 | 31.694, -27.047, 24.809 | 0.000, 2.350, 40.330 | 0.010, 0.010, 0.010 | 326 | SimpleFarm.001 |
| flag_SimpleFarm_0 | 0.236, 0.049, 0.537 | -31.104, -23.554, 2.018 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 28 | SimpleFarm.001 |
| road_Dirt_Corner_SimpleFarm_0 | 25.000, 25.000, 0.575 | -50.820, 23.073, 0.000 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 64 | SimpleFarm.001 |
| road_Dirt_Driveway_1_SimpleFarm_0 | 10.000, 10.000, 0.770 | -30.820, -41.927, 0.000 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 66 | SimpleFarm.001 |
| road_Dirt_Driveway_SimpleFarm_0 | 10.000, 10.000, 0.770 | -30.820, -21.927, 0.000 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 66 | SimpleFarm.001 |
| road_Dirt_Intersection_SimpleFarm_0 | 15.000, 30.000, 0.575 | -50.820, -41.927, 0.000 | 0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 64 | SimpleFarm.001 |
| road_Dirt_Straight_1_SimpleFarm_0 | 10.000, 10.000, 0.575 | -30.820, -31.927, 0.000 | 0.000, -0.000, -90.000 | 0.020, 0.010, 0.010 | 16 | SimpleFarm.001 |
| road_Dirt_Straight_2_SimpleFarm_0 | 10.000, 35.000, 0.575 | -50.820, -11.927, 0.000 | 0.000, -0.000, 90.000 | 0.070, 0.010, 0.010 | 16 | SimpleFarm.001 |
| road_Dirt_Straight_3_SimpleFarm_0 | 10.000, 10.000, 0.575 | -50.820, -51.927, 0.000 | 0.000, -0.000, 90.000 | 0.020, 0.010, 0.010 | 16 | SimpleFarm.001 |
| road_Dirt_Straight_SimpleFarm_0 | 10.000, 45.000, 0.575 | -30.820, 23.073, 0.000 | 0.000, -0.000, -90.000 | 0.090, 0.010, 0.010 | 16 | SimpleFarm.001 |
| road_Dirt_Transition_1_SimpleFarm_0 | 20.000, 5.000, 0.770 | -30.820, -51.927, 0.000 | 0.000, -0.000, -90.000 | 0.010, 0.010, 0.010 | 92 | SimpleFarm.001 |

### Materials

| Material | Base color RGBA | Metallic | Roughness | Image bindings |
| --- | --- | ---: | ---: | --- |
| GrassFarm.001 | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.6000000238418579 | Image_1 |
| SimpleFarm.001 | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.6000000238418579 | Image_0 |
| SimpleFarm_Scarecrow.001 | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.6000000238418579 | Image_2 |

### Textures

| Image | Dimensions | Channels | Packed bytes |
| --- | --- | ---: | ---: |
| Image_0 | [512, 512] | 4 | 16793 |
| Image_1 | [512, 512] | 4 | 541367 |
| Image_2 | [512, 512] | 4 | 17053 |

Animation actions: None.

## dist/homestead2.glb

SHA-256: `da3aed8c2f31f93cf1b039e8dd7fdfef26be256ec52f96b16868b899abaac948`

[Preview](previews/file-12.png)

| Object | Dimensions X/Y/Z | Origin X/Y/Z | Rotation XYZ degrees | Scale XYZ | Triangles | Materials |
| --- | --- | --- | --- | --- | ---: | --- |
| Building_Barn_Big_01_SimpleFarm_0 | 23.877, 25.293, 16.368 | 10.000, 4.000, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 802 | SimpleFarm.001 |
| Building_Barn_Small_03_SimpleFarm_0 | 16.084, 12.076, 15.977 | 6.000, 24.000, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 658 | SimpleFarm.001 |
| Building_Cottage_03_SimpleFarm_0 | 15.400, 15.250, 13.297 | 0.000, -35.963, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 668 | SimpleFarm.001 |
| Building_Farm_House_03_SimpleFarm_0 | 17.948, 20.977, 17.154 | 0.000, -57.845, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 982 | SimpleFarm.001 |
| Building_Outhouse_SimpleFarm_0 | 3.655, 2.598, 5.274 | 17.500, -21.595, -0.000 | -0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 144 | SimpleFarm.001 |
| Building_Shed_01_SimpleFarm_0 | 22.791, 11.284, 7.833 | -29.000, -64.000, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 156 | SimpleFarm.001 |
| Building_Windmill_SimpleFarm_0 | 8.746, 9.108, 23.999 | 14.354, -47.286, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 540 | SimpleFarm.001 |
| Crop_Cutter_SimpleFarm_0 | 1.248, 9.066, 1.081 | -30.822, -15.000, 1.718 | -0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 200 | SimpleFarm.001 |
| Crop_Tube_SimpleFarm_0 | 5.342, 5.705, 2.776 | -35.437, -15.000, 3.660 | -0.000, 0.000, -137.365 | 0.010, 0.010, 0.010 | 148 | SimpleFarm.001 |
| Digger_Attachment_Base_1_SimpleFarm_0 | 2.074, 2.633, 1.221 | -37.184, -47.553, 2.426 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 104 | SimpleFarm.001 |
| Digger_Attachment_Base_SimpleFarm_0 | 2.074, 2.633, 1.221 | -5.166, 10.529, 2.351 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 104 | SimpleFarm.001 |
| Digger_Attachment_Bucket_1_SimpleFarm_0 | 3.048, 1.648, 1.121 | -38.215, -43.668, 0.839 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 54 | SimpleFarm.001 |
| Digger_Attachment_Bucket_SimpleFarm_0 | 3.048, 1.648, 1.121 | -6.197, 14.414, 0.764 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 54 | SimpleFarm.001 |
| Digger_Attachment_Mid_1_SimpleFarm_0 | 2.070, 1.974, 3.074 | -38.219, -45.354, 3.172 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 160 | SimpleFarm.001 |
| Digger_Attachment_Mid_SimpleFarm_0 | 2.070, 1.974, 3.074 | -6.201, 12.729, 3.097 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 160 | SimpleFarm.001 |
| Env_Crop_Cabbage_1_SimpleFarm_0 | 10.000, 10.000, 0.433 | -40.000, 20.000, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 534 | SimpleFarm.001 |
| Env_Crop_Cabbage_SimpleFarm_0 | 10.000, 10.000, 0.433 | -50.000, 20.000, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 534 | SimpleFarm.001 |
| Env_Crop_Carrot_1_SimpleFarm_0 | 10.000, 10.000, 1.016 | -30.000, 20.000, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 684 | SimpleFarm.001 |
| Env_Crop_Carrot_SimpleFarm_0 | 10.000, 10.000, 1.016 | -20.000, 20.000, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 684 | SimpleFarm.001 |
| Env_Crop_Corn_Mature_1_SimpleFarm_0 | 10.000, 10.000, 4.792 | -30.000, 10.000, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 2972 | SimpleFarm.001 |
| Env_Crop_Corn_Mature_2_SimpleFarm_0 | 10.000, 10.000, 4.792 | -40.000, 10.000, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 2972 | SimpleFarm.001 |
| Env_Crop_Corn_Mature_SimpleFarm_0 | 10.000, 10.000, 4.792 | -20.000, 10.000, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 2972 | SimpleFarm.001 |
| Env_Crop_Corn_Young_SimpleFarm_0 | 10.000, 10.000, 3.784 | -50.000, 10.000, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 2252 | SimpleFarm.001 |
| Env_Crop_Maze_1_SimpleFarm_0 | 10.000, 10.000, 3.784 | -40.000, 0.000, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 2252 | SimpleFarm.001 |
| Env_Crop_Maze_2_SimpleFarm_0 | 10.000, 10.000, 3.784 | -50.000, 0.000, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 2252 | SimpleFarm.001 |
| Env_Crop_Maze_SimpleFarm_0 | 10.000, 10.000, 3.784 | -30.000, 0.000, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 2252 | SimpleFarm.001 |
| Env_Crop_Seedling_1_SimpleFarm_0 | 30.000, 9.989, 0.433 | 0.000, -20.000, -0.000 | 0.000, -0.000, 0.000 | 0.030, 0.010, 0.010 | 170 | SimpleFarm.001 |
| Env_Crop_Seedling_SimpleFarm_0 | 20.000, 9.989, 0.433 | -30.000, -20.000, -0.000 | 0.000, -0.000, 0.000 | 0.020, 0.010, 0.010 | 170 | SimpleFarm.001 |
| Env_Dirt_1_SimpleFarm_0 | 30.000, 40.000, 0.000 | 0.000, -10.000, -0.000 | 0.000, -0.000, 0.000 | 0.030, 0.040, 0.010 | 2 | SimpleFarm.001 |
| Env_Dirt_2_SimpleFarm_0 | 32.000, 20.000, 0.000 | -50.000, -70.000, -0.000 | 0.000, -0.000, 0.000 | 0.032, 0.020, 0.010 | 2 | SimpleFarm.001 |
| Env_Dirt_Plough_1_SimpleFarm_0 | 20.000, 10.000, 0.294 | -50.000, -20.000, -0.000 | 0.000, -0.000, 0.000 | 0.020, 0.010, 0.010 | 34 | SimpleFarm.001 |
| Env_Dirt_Plough_2_SimpleFarm_0 | 10.000, 10.000, 0.294 | -20.000, 0.000, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 34 | SimpleFarm.001 |
| Env_Dirt_Plough_SimpleFarm_0 | 40.000, 10.000, 0.294 | -50.000, -10.000, -0.000 | 0.000, -0.000, 0.000 | 0.040, 0.010, 0.010 | 34 | SimpleFarm.001 |
| Env_Dirt_Road_Corner_1_SimpleFarm_0 | 10.000, 10.000, 0.160 | -10.000, -20.000, -0.000 | -0.000, 0.000, -180.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Env_Dirt_Road_Corner_2_SimpleFarm_0 | 10.000, 10.000, 0.160 | -10.000, -30.000, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Env_Dirt_Road_Corner_SimpleFarm_0 | 10.000, 10.000, 0.160 | -20.000, -50.000, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Env_Dirt_Road_End_SimpleFarm_0 | 10.000, 10.000, 0.160 | -10.000, 20.000, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 80 | SimpleFarm.001 |
| Env_Dirt_Road_Straight_1_SimpleFarm_0 | 10.000, 10.000, 0.160 | -20.000, -40.000, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.005, 0.010 | 102 | SimpleFarm.001 |
| Env_Dirt_Road_Straight_2_SimpleFarm_0 | 10.000, 20.000, 0.160 | -10.000, -20.000, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 102 | SimpleFarm.001 |
| Env_Dirt_Road_Straight_3_SimpleFarm_0 | 10.000, 20.000, 0.160 | -10.000, 0.000, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 102 | SimpleFarm.001 |
| Env_Dirt_Road_Straight_SimpleFarm_0 | 30.000, 10.000, 0.160 | -50.000, -40.000, -0.000 | -0.000, 0.000, -90.000 | 0.010, 0.015, 0.010 | 102 | SimpleFarm.001 |
| Env_Dirt_SimpleFarm_0 | 30.000, 20.000, 0.000 | -50.000, -40.000, -0.000 | 0.000, -0.000, 0.000 | 0.030, 0.020, 0.010 | 2 | SimpleFarm.001 |
| Env_Grass_1_SimpleFarm_0 | 8.000, 20.000, 0.000 | -18.000, -70.000, -0.000 | 0.000, -0.000, 0.000 | 0.008, 0.020, 0.010 | 2 | SimpleFarm.001 |
| Env_Grass_1_SimpleFarm_0.001 | 5.000, 45.000, 0.000 | -75.000, -35.000, -0.000 | 0.000, -0.000, 0.000 | 0.005, 0.045, 0.010 | 2 | SimpleFarm.001 |
| Env_Grass_2_SimpleFarm_0 | 5.000, 20.000, 0.000 | -75.000, -75.000, -0.000 | 0.000, -0.000, 0.000 | 0.005, 0.020, 0.010 | 2 | SimpleFarm.001 |
| Env_Grass_SimpleFarm_0 | 30.000, 50.000, 0.000 | -10.000, -70.000, -0.000 | 0.000, -0.000, 0.000 | 0.030, 0.050, 0.010 | 2 | SimpleFarm.001 |
| Env_Plant_Cabbage_SimpleFarm_0 | 0.931, 0.875, 0.421 | -39.820, -3.010, 0.220 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 18 | SimpleFarm.001 |
| Env_Plant_Carrot_SimpleFarm_0 | 0.342, 0.342, 1.175 | -38.350, -3.010, 0.220 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 36 | SimpleFarm.001 |
| Env_Plant_Corn_Mature_SimpleFarm_0 | 1.165, 1.165, 4.792 | -35.340, -3.010, 0.200 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 66 | SimpleFarm.001 |
| Env_Plant_Maze_SimpleFarm_0 | 1.367, 1.367, 3.784 | -36.670, -3.010, 0.200 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 50 | SimpleFarm.001 |
| Env_Plant_Seedling_SimpleFarm_0 | 0.362, 0.327, 0.255 | -41.250, -3.010, 0.220 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 10 | SimpleFarm.001 |
| Gate_01_1_SimpleFarm_0 | 2.401, 1.777, 2.382 | -50.000, -67.765, 1.191 | 0.000, 0.000, -56.119 | 0.010, 0.010, 0.010 | 44 | SimpleFarm.001 |
| Gate_01_SimpleFarm_0 | 0.404, 2.655, 2.382 | -34.872, -31.000, 1.191 | 0.000, 0.000, -0.932 | 0.010, 0.010, 0.010 | 44 | SimpleFarm.001 |
| Gate_02_1_SimpleFarm_0 | 2.414, 1.826, 2.382 | -50.000, -62.195, 1.191 | 0.000, -0.000, 55.304 | 0.010, 0.010, 0.010 | 44 | SimpleFarm.001 |
| Gate_02_SimpleFarm_0 | 2.686, 0.361, 2.382 | -29.302, -31.000, 1.191 | -0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 44 | SimpleFarm.001 |
| Hay_Collector_SimpleFarm_0 | 3.109, 0.719, 0.622 | -15.355, -32.875, 0.638 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 200 | SimpleFarm.001 |
| Hay_Cutter_SimpleFarm_0 | 1.248, 9.066, 1.081 | -19.929, 4.763, 1.718 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 200 | SimpleFarm.001 |
| Hay_Tube_SimpleFarm_0 | 0.507, 5.586, 0.722 | -15.499, 3.160, 4.367 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 56 | SimpleFarm.001 |
| Plane_GrassFarm_0 | 111.886, 110.100, 0.000 | -22.017, -22.402, -0.020 | 90.000, -0.000, 0.000 | 0.112, 0.110, 0.000 | 200 | GrassFarm.001 |
| Plow_Hook_01_SimpleFarm_0 | 3.175, 2.487, 2.168 | -16.065, -6.919, 1.675 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 336 | SimpleFarm.001 |
| Plow_Hook_02_SimpleFarm_0 | 3.175, 2.487, 2.168 | -18.266, -6.919, 1.675 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 336 | SimpleFarm.001 |
| Plow_Hook_03_SimpleFarm_0 | 3.175, 2.487, 2.168 | -20.467, -6.919, 1.675 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 336 | SimpleFarm.001 |
| Plow_Hook_04_SimpleFarm_0 | 3.175, 2.487, 2.168 | -22.668, -6.919, 1.675 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 336 | SimpleFarm.001 |
| Plow_Hook_05_SimpleFarm_0 | 3.175, 2.487, 2.168 | -24.869, -6.919, 1.675 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 336 | SimpleFarm.001 |
| Plow_Wheel_Brace_SimpleFarm_0 | 1.454, 1.366, 1.187 | -15.587, -6.910, 1.837 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Chicken_Coop_02_SimpleFarm_0 | 5.331, 5.103, 5.883 | -30.002, -24.000, -0.000 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 212 | SimpleFarm.001 |
| Prop_Chicken_Coop_03_SimpleFarm_0 | 5.331, 4.073, 5.883 | -29.705, -29.407, -0.000 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 168 | SimpleFarm.001 |
| Prop_Chicken_Feed_1_SimpleFarm_0 | 1.311, 1.311, 0.540 | -31.531, -25.360, -0.000 | -0.000, 0.000, -180.000 | 0.010, 0.010, 0.010 | 50 | SimpleFarm.001 |
| Prop_Chicken_Feed_SimpleFarm_0 | 1.311, 1.311, 0.540 | -31.263, -30.152, -0.000 | -0.000, 0.000, -180.000 | 0.010, 0.010, 0.010 | 50 | SimpleFarm.001 |
| Prop_Fence_Brown_10_SimpleFarm_0 | 0.361, 10.180, 2.382 | -50.000, 10.000, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_11_SimpleFarm_0 | 0.361, 10.180, 2.382 | -50.000, 20.000, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_12_SimpleFarm_0 | 10.180, 0.361, 2.382 | -50.000, 30.000, 0.000 | -0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_13_SimpleFarm_0 | 10.180, 0.361, 2.382 | -40.000, 30.000, 0.000 | -0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_14_SimpleFarm_0 | 10.180, 0.361, 2.382 | -30.000, 30.000, 0.000 | -0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_15_SimpleFarm_0 | 10.180, 0.361, 2.382 | -10.000, 30.000, 0.000 | -0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_16_SimpleFarm_0 | 10.180, 0.361, 2.382 | 0.000, 30.000, 0.000 | -0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_17_SimpleFarm_0 | 10.180, 0.361, 2.382 | -20.000, 30.000, 0.000 | -0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_18_SimpleFarm_0 | 10.180, 0.361, 2.382 | 0.000, -70.000, -0.000 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_19_SimpleFarm_0 | 10.180, 0.361, 2.382 | 10.000, -70.000, -0.000 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_1_SimpleFarm_0 | 0.361, 10.180, 2.382 | -50.000, -20.000, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_20_SimpleFarm_0 | 10.180, 0.361, 2.382 | 20.000, -70.000, -0.000 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_21_SimpleFarm_0 | 0.361, 10.180, 2.382 | 20.000, -60.000, -0.000 | -0.000, 0.000, -180.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_22_SimpleFarm_0 | 0.361, 10.180, 2.382 | 20.000, -50.000, -0.000 | -0.000, 0.000, -180.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_23_SimpleFarm_0 | 0.361, 10.180, 2.382 | 20.000, -40.000, -0.000 | -0.000, 0.000, -180.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_24_SimpleFarm_0 | 10.180, 0.361, 2.382 | 10.000, 30.000, 0.000 | -0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_25_SimpleFarm_0 | 0.361, 10.180, 2.382 | 20.000, -30.000, -0.000 | -0.000, 0.000, -180.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_26_SimpleFarm_0 | 0.361, 10.180, 2.382 | 20.000, -20.000, -0.000 | -0.000, 0.000, -180.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_27_SimpleFarm_0 | 10.180, 0.361, 2.382 | 30.000, -20.000, -0.000 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_28_SimpleFarm_0 | 0.361, 10.180, 2.382 | 30.000, -10.000, -0.000 | -0.000, 0.000, -180.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_29_SimpleFarm_0 | 0.361, 10.180, 2.382 | 30.000, 0.000, 0.000 | -0.000, 0.000, -180.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_2_SimpleFarm_0 | 0.361, 10.180, 2.382 | -50.000, -30.000, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_30_SimpleFarm_0 | 0.361, 10.180, 2.382 | 30.000, 10.000, 0.000 | -0.000, 0.000, -180.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_31_SimpleFarm_0 | 0.361, 10.180, 2.382 | 30.000, 20.000, 0.000 | -0.000, 0.000, -180.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_3_SimpleFarm_0 | 0.361, 10.180, 2.382 | -50.000, -60.000, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_4_SimpleFarm_0 | 10.180, 0.361, 2.382 | -40.000, -70.000, -0.000 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_5_SimpleFarm_0 | 10.180, 0.361, 2.382 | -30.000, -70.000, -0.000 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_6_SimpleFarm_0 | 10.180, 0.361, 2.382 | -20.000, -70.000, -0.000 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_7_SimpleFarm_0 | 10.180, 0.361, 2.382 | -10.000, -70.000, -0.000 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_8_SimpleFarm_0 | 0.361, 10.180, 2.382 | -50.000, -10.000, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_9_SimpleFarm_0 | 0.361, 10.180, 2.382 | -50.000, 0.000, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown_SimpleFarm_0 | 0.361, 10.180, 2.382 | -50.000, -40.000, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown__1__SimpleFarm_0 | 0.462, 10.183, 2.382 | -74.320, -49.550, -0.000 | 0.000, -0.000, 0.570 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Brown__2__SimpleFarm_0 | 0.462, 10.183, 2.382 | -75.000, 16.100, 0.000 | 0.000, -0.000, 0.570 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_Gate_Brown_SimpleFarm_0 | 0.361, 10.180, 2.382 | -50.000, -70.000, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 66 | SimpleFarm.001 |
| Prop_Fence_Gate_White_SimpleFarm_0 | 10.180, 0.361, 2.382 | -37.106, -31.000, -0.000 | -0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 66 | SimpleFarm.001 |
| Prop_Fence_Ranch_Sign_SimpleFarm_0 | 2.350, 10.180, 5.967 | -50.000, -50.000, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 150 | SimpleFarm.001 |
| Prop_Fence_White_1_SimpleFarm_0 | 0.361, 10.180, 2.382 | -37.106, -21.000, -0.000 | -0.000, 0.000, -180.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_White_2_SimpleFarm_0 | 10.180, 0.361, 2.382 | -27.106, -21.000, -0.000 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Fence_White_SimpleFarm_0 | 0.361, 10.180, 2.382 | -27.106, -31.000, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 70 | SimpleFarm.001 |
| Prop_Haybale_01_1_SimpleFarm_0 | 1.348, 2.000, 1.348 | -46.231, -34.586, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 36 | SimpleFarm.001 |
| Prop_Haybale_01_2_SimpleFarm_0 | 2.326, 2.396, 1.348 | -32.579, -35.442, 0.822 | -0.000, 0.000, -139.350 | 0.010, 0.010, 0.010 | 36 | SimpleFarm.001 |
| Prop_Haybale_01_3_SimpleFarm_0 | 2.326, 2.396, 1.348 | -33.686, -36.393, 0.822 | -0.000, 0.000, -139.350 | 0.010, 0.010, 0.010 | 36 | SimpleFarm.001 |
| Prop_Haybale_01_4_SimpleFarm_0 | 1.348, 2.000, 1.348 | -39.090, -36.914, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 36 | SimpleFarm.001 |
| Prop_Haybale_01_SimpleFarm_0 | 1.348, 2.000, 1.348 | -46.231, -67.714, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 36 | SimpleFarm.001 |
| Prop_Haybale_02_1_SimpleFarm_0 | 2.126, 2.000, 1.841 | -23.157, -21.298, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 60 | SimpleFarm.001 |
| Prop_Haybale_02_2_SimpleFarm_0 | 2.126, 2.000, 1.841 | -1.928, 28.039, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 60 | SimpleFarm.001 |
| Prop_Haybale_02_3_SimpleFarm_0 | 2.000, 2.126, 1.841 | 1.243, 10.594, -0.070 | -0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 60 | SimpleFarm.001 |
| Prop_Haybale_02_4_SimpleFarm_0 | 2.000, 2.126, 1.841 | 4.055, 10.594, -0.070 | -0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 60 | SimpleFarm.001 |
| Prop_Haybale_02_SimpleFarm_0 | 2.126, 2.000, 1.841 | -25.528, -21.298, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 60 | SimpleFarm.001 |
| Prop_Haybale_Stack_1_SimpleFarm_0 | 4.319, 4.119, 2.655 | 3.324, 15.962, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 360 | SimpleFarm.001 |
| Prop_Haybale_Stack_2_SimpleFarm_0 | 4.319, 4.119, 2.655 | 16.453, 12.175, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 360 | SimpleFarm.001 |
| Prop_Haybale_Stack_SimpleFarm_0 | 4.319, 4.119, 2.655 | -42.934, -67.398, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 360 | SimpleFarm.001 |
| Prop_Haypile_SimpleFarm_0 | 4.672, 4.046, 4.157 | -15.340, -66.384, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 54 | SimpleFarm.001 |
| Prop_Letter_Box1_SimpleFarm_0 | 0.919, 0.485, 0.568 | -50.017, -41.360, 0.381 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 40 | SimpleFarm.001 |
| Prop_Pig_Pen_1_SimpleFarm_0 | 12.000, 11.849, 3.930 | 24.973, 24.996, 0.000 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 514 | SimpleFarm.001 |
| Prop_Pig_Pen_SimpleFarm_0 | 12.000, 11.849, 3.930 | -43.350, -26.000, -0.000 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 514 | SimpleFarm.001 |
| Prop_PitchFork_01_SimpleFarm_0 | 0.538, 0.933, 3.489 | -27.801, -31.248, 1.352 | 76.376, -0.000, 0.000 | 0.010, 0.010, 0.010 | 100 | SimpleFarm.001 |
| Prop_PitchFork_02_SimpleFarm_0 | 0.538, 1.093, 3.511 | -28.444, -31.232, 1.417 | 76.376, -0.000, 0.000 | 0.010, 0.010, 0.010 | 116 | SimpleFarm.001 |
| Prop_ScareCrow_SimpleFarm_Scarecrow_0 | 1.165, 3.397, 3.626 | -45.680, -6.950, 0.243 | 0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 322 | SimpleFarm_Scarecrow.001 |
| Prop_Tree_Apple_1_SimpleFarm_0 | 4.329, 4.722, 4.681 | 17.504, -40.389, -0.023 | 0.000, -0.000, 26.599 | 0.010, 0.010, 0.010 | 240 | SimpleFarm.001 |
| Prop_Tree_Apple_2_SimpleFarm_0 | 3.344, 4.119, 4.681 | 28.021, -3.264, -0.023 | 0.000, -0.000, 6.492 | 0.010, 0.010, 0.010 | 240 | SimpleFarm.001 |
| Prop_Tree_Apple_3_SimpleFarm_0 | 4.329, 4.722, 4.681 | 8.496, -28.405, -0.023 | 0.000, -0.000, 26.599 | 0.010, 0.010, 0.010 | 240 | SimpleFarm.001 |
| Prop_Tree_Apple_SimpleFarm_0 | 4.372, 4.740, 4.681 | 28.094, -7.591, -0.023 | 0.000, 0.000, -27.821 | 0.010, 0.010, 0.010 | 240 | SimpleFarm.001 |
| Prop_Tree_Lemon_SimpleFarm_0 | 4.089, 4.602, 4.681 | 17.504, -31.581, -0.023 | 0.000, -0.000, 20.666 | 0.010, 0.010, 0.010 | 240 | SimpleFarm.001 |
| Prop_Tree_NoApples_SimpleFarm_0 | 3.605, 4.301, 4.681 | 11.700, -27.050, -0.000 | 0.000, -0.000, 16.440 | 0.010, 0.010, 0.010 | 132 | SimpleFarm.001 |
| Prop_Tree_NoLemons_SimpleFarm_0 | 2.667, 3.697, 4.681 | 7.010, -22.500, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 132 | SimpleFarm.001 |
| Prop_Tree_NoOranges_SimpleFarm_0 | 3.934, 4.460, 4.681 | 11.700, -22.500, -0.000 | 0.000, 0.000, -23.830 | 0.010, 0.010, 0.010 | 132 | SimpleFarm.001 |
| Prop_Tree_Orange_SimpleFarm_0 | 4.551, 4.798, 4.681 | 17.504, -35.881, -0.023 | 0.000, 0.000, -33.561 | 0.010, 0.010, 0.010 | 240 | SimpleFarm.001 |
| Prop_Trough_1_SimpleFarm_0 | 1.820, 5.145, 1.016 | -35.881, -24.109, -0.000 | -0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 28 | SimpleFarm.001 |
| Prop_Trough_SimpleFarm_0 | 1.820, 5.145, 1.016 | -48.727, -51.622, -0.000 | -0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 28 | SimpleFarm.001 |
| Prop_Water_Tower_SimpleFarm_0 | 7.172, 6.313, 12.531 | 16.298, -25.974, -0.000 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 238 | SimpleFarm.001 |
| Prop_Well_SimpleFarm_0 | 3.447, 2.942, 2.952 | -13.262, -54.111, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 246 | SimpleFarm.001 |
| Prop_Wheel_Barrow_01_1_SimpleFarm_0 | 2.727, 3.252, 1.590 | -27.013, -58.373, -0.000 | 0.000, 0.000, -33.930 | 0.006, 0.006, 0.006 | 192 | SimpleFarm.001 |
| Prop_Wheel_Barrow_01_SimpleFarm_0 | 2.386, 3.330, 1.590 | -38.175, -34.216, -0.000 | 0.000, -0.000, 24.800 | 0.006, 0.006, 0.006 | 192 | SimpleFarm.001 |
| Vehicle_Farm_Flatbed_02_SimpleFarm_0 | 8.286, 7.333, 2.625 | -29.614, -51.834, -0.019 | -0.000, -0.000, 125.100 | 0.010, 0.010, 0.010 | 614 | SimpleFarm.001 |
| Vehicle_Farm_Flatbed_03_SimpleFarm_0 | 8.398, 6.482, 2.625 | 0.131, -24.402, -0.000 | -0.000, -0.000, 114.800 | 0.010, 0.010, 0.010 | 614 | SimpleFarm.001 |
| Vehicle_Farm_Ute_01_SimpleFarm_0 | 3.500, 7.068, 2.537 | -2.279, -9.729, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 606 | SimpleFarm.001 |
| Vehicle_Farm_Ute_02_SimpleFarm_0 | 7.677, 7.202, 2.537 | -31.705, -34.680, -0.000 | 0.000, 0.000, -50.400 | 0.010, 0.010, 0.010 | 606 | SimpleFarm.001 |
| Vehicle_Farm_Ute_03_SimpleFarm_0 | 7.068, 3.500, 2.537 | -44.840, -44.900, -0.000 | -0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 606 | SimpleFarm.001 |
| Vehicle_Harvester_01_SimpleFarm_0 | 11.118, 10.000, 4.945 | -36.997, -15.000, -0.000 | -0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 734 | SimpleFarm.001 |
| Vehicle_Harvester_Hay_01_SimpleFarm_0 | 12.122, 10.000, 4.364 | -14.720, 4.763, 0.000 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 856 | SimpleFarm.001 |
| Vehicle_Haybaler_03_SimpleFarm_0 | 4.006, 11.679, 3.758 | -15.355, -29.811, 0.048 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 894 | SimpleFarm.001 |
| Vehicle_Plow_01_SimpleFarm_0 | 11.964, 0.781, 0.756 | -27.298, -6.919, -0.000 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 92 | SimpleFarm.001 |
| Vehicle_Tractor_01_SimpleFarm_0 | 7.030, 3.786, 4.036 | -27.298, -6.919, -0.000 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 884 | SimpleFarm.001 |
| Vehicle_Tractor_02_SimpleFarm_0 | 3.786, 7.030, 4.036 | -43.190, -58.808, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 920 | SimpleFarm.001 |
| Vehicle_Tractor_Classic_01_SimpleFarm_0 | 3.399, 7.016, 3.682 | -7.800, 25.811, 0.000 | -0.000, 0.000, -180.000 | 0.010, 0.010, 0.010 | 1108 | SimpleFarm.001 |
| Vehicle_Tractor_Classic_02_SimpleFarm_0 | 3.399, 7.016, 3.682 | -21.677, -53.983, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 1108 | SimpleFarm.001 |
| Vehicle_Tractor_Digger_02_SimpleFarm_0 | 3.786, 7.030, 4.036 | -37.184, -48.278, 0.075 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 920 | SimpleFarm.001 |
| Vehicle_Tractor_Digger_03_SimpleFarm_0 | 3.786, 7.030, 4.036 | -5.166, 9.805, 0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 920 | SimpleFarm.001 |
| Vehicle_Tractor_New_01_SimpleFarm_0 | 6.650, 7.941, 4.038 | -13.935, -27.398, 0.048 | 0.000, 0.000, -28.393 | 0.010, 0.010, 0.010 | 830 | SimpleFarm.001 |
| Vehicle_Tractor_New_03_SimpleFarm_0 | 3.786, 6.980, 4.038 | -29.175, -63.198, -0.000 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 830 | SimpleFarm.001 |
| Wheel_1_SimpleFarm_0 | 0.526, 0.882, 1.034 | -38.701, -33.077, 0.490 | 0.000, -0.000, 24.800 | 0.006, 0.006, 0.006 | 44 | SimpleFarm.001 |
| Wheel_2_SimpleFarm_0 | 0.638, 0.836, 1.034 | -26.313, -57.332, 0.490 | 0.000, 0.000, -33.930 | 0.006, 0.006, 0.006 | 44 | SimpleFarm.001 |
| Wheel_SimpleFarm_0 | 1.368, 0.407, 1.368 | -14.381, -7.905, 0.684 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_10_SimpleFarm_0 | 2.534, 0.784, 2.534 | -34.866, -13.151, 1.267 | -0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_11_SimpleFarm_0 | 0.757, 1.924, 1.924 | -38.615, -46.375, 1.037 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_12_SimpleFarm_0 | 0.994, 0.884, 1.082 | -30.892, -32.245, 0.541 | 0.000, 0.000, -50.400 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_13_SimpleFarm_0 | 0.488, 1.423, 1.423 | -6.328, 23.769, 0.711 | -0.000, 0.000, -180.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_14_SimpleFarm_0 | 1.152, 0.951, 1.167 | -30.829, -54.345, 0.562 | -0.000, -0.000, 125.100 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_15_SimpleFarm_0 | 0.253, 1.082, 1.082 | -3.636, -7.550, 0.541 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_1_SimpleFarm_0 | 0.757, 1.924, 1.924 | -30.606, -61.425, 0.962 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_2_SimpleFarm_0 | 0.488, 1.423, 1.423 | -23.149, -51.941, 0.711 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_3_SimpleFarm_0 | 2.534, 0.754, 2.534 | -16.868, 2.946, 1.267 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_4_SimpleFarm_0 | 1.082, 0.253, 1.082 | -42.661, -43.542, 0.541 | -0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_5_SimpleFarm_0 | 0.757, 1.924, 1.924 | -44.622, -56.905, 0.962 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_6_SimpleFarm_0 | 1.924, 0.757, 1.924 | -29.201, -8.350, 0.962 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_7_SimpleFarm_0 | 0.614, 1.640, 1.640 | -17.051, -35.121, 0.869 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_8_SimpleFarm_0 | 1.203, 0.801, 1.167 | -1.514, -26.656, 0.581 | -0.000, -0.000, 114.800 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_9_SimpleFarm_0 | 1.580, 2.052, 1.924 | -14.351, -25.158, 1.010 | 0.000, 0.000, -28.393 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fl_SimpleFarm_0 | 0.757, 1.924, 1.924 | -6.597, 11.708, 0.962 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_10_SimpleFarm_0 | 2.534, 0.784, 2.534 | -34.866, -16.849, 1.267 | -0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_11_SimpleFarm_0 | 0.757, 1.924, 1.924 | -35.753, -46.375, 1.037 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_12_SimpleFarm_0 | 0.994, 0.884, 1.082 | -29.161, -34.338, 0.541 | 0.000, 0.000, -50.400 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_13_SimpleFarm_0 | 0.488, 1.423, 1.423 | -9.232, 23.769, 0.711 | -0.000, 0.000, -180.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_14_SimpleFarm_0 | 1.152, 0.951, 1.167 | -32.388, -52.126, 0.562 | -0.000, -0.000, 125.100 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_15_SimpleFarm_0 | 0.253, 1.082, 1.082 | -0.921, -7.550, 0.541 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_1_SimpleFarm_0 | 0.757, 1.924, 1.924 | -27.744, -61.425, 0.962 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_2_SimpleFarm_0 | 0.488, 1.423, 1.423 | -20.245, -51.941, 0.711 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_3_SimpleFarm_0 | 2.534, 0.754, 2.534 | -16.868, 6.580, 1.267 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_4_SimpleFarm_0 | 1.082, 0.253, 1.082 | -42.661, -46.258, 0.541 | -0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_5_SimpleFarm_0 | 0.757, 1.924, 1.924 | -41.759, -56.905, 0.962 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_6_SimpleFarm_0 | 1.924, 0.757, 1.924 | -29.201, -5.488, 0.962 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_7_SimpleFarm_0 | 0.614, 1.640, 1.640 | -13.659, -35.121, 0.869 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_8_SimpleFarm_0 | 1.203, 0.801, 1.167 | -2.652, -24.194, 0.581 | -0.000, -0.000, 114.800 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_9_SimpleFarm_0 | 1.580, 2.052, 1.924 | -11.833, -26.519, 1.010 | 0.000, 0.000, -28.393 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_fr_SimpleFarm_0 | 0.757, 1.924, 1.924 | -3.735, 11.708, 0.962 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_10_SimpleFarm_0 | 2.219, 0.833, 2.219 | -39.417, -12.903, 1.110 | -0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_11_SimpleFarm_0 | 0.747, 2.511, 2.511 | -38.829, -50.179, 1.331 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_12_SimpleFarm_0 | 0.994, 0.884, 1.082 | -34.302, -35.066, 0.541 | 0.000, 0.000, -50.400 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_13_SimpleFarm_0 | 0.747, 2.511, 2.511 | -6.135, 27.959, 1.256 | -0.000, 0.000, -180.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_14_SimpleFarm_0 | 1.152, 0.951, 1.167 | -27.013, -51.664, 0.562 | -0.000, -0.000, 125.100 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_15_SimpleFarm_0 | 0.253, 1.082, 1.082 | -3.636, -11.976, 0.541 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_1_SimpleFarm_0 | 0.747, 2.511, 2.511 | -30.820, -65.229, 1.256 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_2_SimpleFarm_0 | 0.747, 2.511, 2.511 | -23.342, -56.131, 1.256 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_3_SimpleFarm_0 | 2.219, 0.739, 2.219 | -12.317, 2.896, 1.110 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_4_SimpleFarm_0 | 1.082, 0.253, 1.082 | -47.087, -43.542, 0.541 | -0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_5_SimpleFarm_0 | 0.747, 2.511, 2.511 | -44.836, -60.709, 1.256 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_6_SimpleFarm_0 | 2.511, 0.747, 2.511 | -25.397, -8.564, 1.256 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_7_SimpleFarm_0 | 0.614, 1.640, 1.640 | -17.051, -36.942, 0.869 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_8_SimpleFarm_0 | 1.203, 0.801, 1.167 | 2.720, -24.700, 0.581 | -0.000, -0.000, 114.800 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_9_SimpleFarm_0 | 1.851, 2.564, 2.511 | -16.349, -28.403, 1.304 | 0.000, 0.000, -28.393 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rl_SimpleFarm_0 | 0.747, 2.511, 2.511 | -6.811, 7.903, 1.256 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_10_SimpleFarm_0 | 2.219, 0.833, 2.219 | -39.417, -17.097, 1.110 | -0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_11_SimpleFarm_0 | 0.747, 2.511, 2.511 | -35.539, -50.179, 1.331 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_12_SimpleFarm_0 | 0.994, 0.884, 1.082 | -32.571, -37.159, 0.541 | 0.000, 0.000, -50.400 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_13_SimpleFarm_0 | 0.747, 2.511, 2.511 | -9.425, 27.959, 1.256 | -0.000, 0.000, -180.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_14_SimpleFarm_0 | 1.152, 0.951, 1.167 | -28.572, -49.445, 0.562 | -0.000, -0.000, 125.100 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_15_SimpleFarm_0 | 0.253, 1.082, 1.082 | -0.921, -11.976, 0.541 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_1_SimpleFarm_0 | 0.747, 2.511, 2.511 | -27.530, -65.229, 1.256 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_2_SimpleFarm_0 | 0.747, 2.511, 2.511 | -20.052, -56.131, 1.256 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_3_SimpleFarm_0 | 2.219, 0.739, 2.219 | -12.317, 6.630, 1.110 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_4_SimpleFarm_0 | 1.082, 0.253, 1.082 | -47.087, -46.258, 0.541 | -0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_5_SimpleFarm_0 | 0.747, 2.511, 2.511 | -41.545, -60.709, 1.256 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_6_SimpleFarm_0 | 2.511, 0.747, 2.511 | -25.397, -5.274, 1.256 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_7_SimpleFarm_0 | 0.614, 1.640, 1.640 | -13.659, -36.942, 0.869 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_8_SimpleFarm_0 | 1.203, 0.801, 1.167 | 1.582, -22.238, 0.581 | -0.000, -0.000, 114.800 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_9_SimpleFarm_0 | 1.851, 2.564, 2.511 | -13.454, -29.968, 1.304 | 0.000, 0.000, -28.393 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Wheel_rr_SimpleFarm_0 | 0.747, 2.511, 2.511 | -3.521, 7.903, 1.256 | 0.000, -0.000, 0.000 | 0.010, 0.010, 0.010 | 46 | SimpleFarm.001 |
| Windmil_Top_SimpleFarm_0 | 8.138, 9.035, 4.945 | 14.354, -47.286, 24.846 | 0.000, 2.350, 40.330 | 0.010, 0.010, 0.010 | 116 | SimpleFarm.001 |
| Windmill_Blades_SimpleFarm_0 | 12.250, 11.172, 12.995 | 12.514, -45.120, 24.809 | 0.000, 2.350, 40.330 | 0.010, 0.010, 0.010 | 326 | SimpleFarm.001 |
| flag_SimpleFarm_0 | 0.236, 0.049, 0.537 | -50.284, -41.627, 2.018 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 28 | SimpleFarm.001 |
| road_Dirt_Corner_SimpleFarm_0 | 25.000, 25.000, 0.575 | -70.000, 5.000, 0.000 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 64 | SimpleFarm.001 |
| road_Dirt_Driveway_1_SimpleFarm_0 | 10.000, 10.000, 0.770 | -50.000, -60.000, -0.000 | 0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 66 | SimpleFarm.001 |
| road_Dirt_Driveway_SimpleFarm_0 | 10.000, 10.000, 0.770 | -50.000, -40.000, -0.000 | 0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 66 | SimpleFarm.001 |
| road_Dirt_Intersection_SimpleFarm_0 | 15.000, 30.000, 0.575 | -70.000, -60.000, -0.000 | -0.000, -0.000, 90.000 | 0.010, 0.010, 0.010 | 64 | SimpleFarm.001 |
| road_Dirt_Straight_1_SimpleFarm_0 | 10.000, 10.000, 0.575 | -50.000, -50.000, -0.000 | 0.000, 0.000, -90.000 | 0.020, 0.010, 0.010 | 16 | SimpleFarm.001 |
| road_Dirt_Straight_2_SimpleFarm_0 | 10.000, 35.000, 0.575 | -70.000, -30.000, -0.000 | -0.000, -0.000, 90.000 | 0.070, 0.010, 0.010 | 16 | SimpleFarm.001 |
| road_Dirt_Straight_3_SimpleFarm_0 | 10.000, 10.000, 0.575 | -70.000, -70.000, -0.000 | -0.000, -0.000, 90.000 | 0.020, 0.010, 0.010 | 16 | SimpleFarm.001 |
| road_Dirt_Straight_SimpleFarm_0 | 10.000, 45.000, 0.575 | -50.000, 5.000, 0.000 | 0.000, 0.000, -90.000 | 0.090, 0.010, 0.010 | 16 | SimpleFarm.001 |
| road_Dirt_Transition_1_SimpleFarm_0 | 20.000, 5.000, 0.770 | -50.000, -70.000, -0.000 | 0.000, 0.000, -90.000 | 0.010, 0.010, 0.010 | 92 | SimpleFarm.001 |

### Materials

| Material | Base color RGBA | Metallic | Roughness | Image bindings |
| --- | --- | ---: | ---: | --- |
| GrassFarm.001 | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.6000000238418579 | Image_1 |
| SimpleFarm.001 | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.6000000238418579 | Image_0 |
| SimpleFarm_Scarecrow.001 | 0.800, 0.800, 0.800, 1.000 | 0.0 | 0.6000000238418579 | Image_2 |

### Textures

| Image | Dimensions | Channels | Packed bytes |
| --- | --- | ---: | ---: |
| Image_0 | [512, 512] | 4 | 16793 |
| Image_1 | [512, 512] | 4 | 541367 |
| Image_2 | [512, 512] | 4 | 17053 |

Animation actions: None.