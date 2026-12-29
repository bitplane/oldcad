// File "C:\a8\tcube.c"
// Export object "object01"

#include "Anim8orExport.h"

// cube01
static float cube01_coords[] = {
    -20, -20, -20,
    20, -20, -20,
    20, 20, -20,
    -20, 20, -20,
    -20, -20, 20,
    -20, 20, 20,
    20, 20, 20,
    20, -20, 20,
    -20, -20, -20,
    -20, 20, -20,
    -20, 20, 20,
    -20, -20, 20,
    20, -20, -20,
    20, -20, 20,
    20, 20, 20,
    20, 20, -20,
    -20, 20, -20,
    20, 20, -20,
    20, 20, 20,
    -20, 20, 20,
    -20, -20, -20,
    -20, -20, 20,
    20, -20, 20,
    20, -20, -20,
};

static float cube01_normals[] = {
    0, 0, -1,
    0, 0, -1,
    0, 0, -1,
    0, 0, -1,
    0, 0, 1,
    0, 0, 1,
    0, 0, 1,
    0, 0, 1,
    -1, 0, 0,
    -1, 0, 0,
    -1, 0, 0,
    -1, 0, 0,
    1, 0, 0,
    1, 0, 0,
    1, 0, 0,
    1, 0, 0,
    0, 1, 0,
    0, 1, 0,
    0, 1, 0,
    0, 1, 0,
    0, -1, 0,
    0, -1, 0,
    0, -1, 0,
    0, -1, 0,
};

static float cube01_texcoords[] = {
    0, 0,
    1, 0,
    1, 1,
    0, 1,
    0, 0,
    0, 1,
    1, 1,
    1, 0,
    0, 0,
    0, 1,
    0, 1,
    0, 0,
    1, 0,
    1, 0,
    1, 1,
    1, 1,
    0, 1,
    1, 1,
    1, 1,
    0, 1,
    0, 0,
    0, 0,
    1, 0,
    1, 0,
};

static int cube01_indices[] = {
    0, 2, 1,
    0, 3, 2,
    4, 6, 5,
    4, 7, 6,
    8, 10, 9,
    8, 11, 10,
    12, 14, 13,
    12, 15, 14,
    16, 18, 17,
    16, 19, 18,
    20, 22, 21,
    20, 23, 22,
};

static unsigned char cube01_matindices[] = {
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 0,
};

static Anim8orMaterial cube01_materials[] = {
    {
        { 1, 0, 0, 1, }, // Ambient color
        { 1, 0, 0, 1, }, // Diffuse color
        { 1, 1, 1, 1, }, // Specular color
        { 0, 0, 0, 1, }, // Emissive color
        0.3, 0.7, 0.2, 0, 32, 1,  //Ka, Kd, Ks, Ke, PhongSize, Brilliance
        "", // ambient texture
        "check", // diffuse texture
        "", // speculal texture
        "", // emissive texture
        "", // transparency texture
        "", // bumpmap texture
        "", //  texture
    },
};

static struct Anim8orMesh cube01 = {
    "cube01", 24, 36, cube01_indices, cube01_matindices,
    cube01_coords, cube01_normals, cube01_texcoords, cube01_materials,
};

// Object object01
struct Anim8orObject object_object01 = {
    "object01", 1, // Num Meshes
    &cube01,
};

// End of file "C:\a8\tcube.c"

