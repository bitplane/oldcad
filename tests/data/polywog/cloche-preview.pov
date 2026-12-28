#version 3.7;
global_settings { assumed_gamma 1.0 }
background { color rgb <0.10, 0.14, 0.18> }

camera {
    location <150, 108, -170>
    look_at <0, 18, 0>
    angle 34
}
light_source { <45, 150, -130> color rgb <0.86, 0.82, 0.75> }
light_source { <-115, 55, 90> color rgb <0.35, 0.42, 0.52> }

union {
    #include "cloche.pov"
    scale <1, -1, 1>
}
plane {
    y, -0.3
    pigment { color rgb <0.19, 0.24, 0.29> }
    finish { diffuse 0.68 }
}
