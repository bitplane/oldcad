global_settings { ambient_light rgb<2,2,2> }

camera { location <0.000000,2.000000,-100.000000> look_at <0.000000,2.000000,0.000000> angle 60.000000}

background { color rgb <0.500000,0.500000,0.800000> }

sky_sphere { pigment { gradient y
color_map { [0 color rgb <1,1,1>] [1 color rgb <0,0,.2>] }
scale 2 translate -1 }
}

#declare Default =
texture {
pigment { color rgbt <1.000000,0.999999,1.000000,0.000000> }
finish {
diffuse 1.000000
specular 0.000000
reflection 0.000000
}}

intersection {
plane {<0.00000,-1.00000,0.00000>,0.00000
texture {Default}}
plane {<-0.55470,0.83205,0.00000>,7.62713
texture {Default}}
plane {<0.55470,0.83205,-0.00000>,-0.13868
texture {Default}}
plane {<0.00000,0.00000,-1.00000>,-4.00000
texture {Default}}
plane {<1.00000,0.00000,0.00000>,-4.00000
texture {Default}}
plane {<0.00000,-0.00000,1.00000>,4.30000
texture {Default}}
plane {<-1.00000,0.00000,0.00000>,10.00000
texture {Default}}
bounded_by{ box { <-10.00000,0.00000,4.00000>,<-4.00000,4.50000,4.30000> }}
}
