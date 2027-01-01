// Created by Metasequoia

camera {
  location <0, 0, -1000.000000>
  look_at <0, 0, 0>
}

light_source { <500.000000, 500.000000, -1000.000000> color rgb 1 }

#declare MQODefault = texture {
  pigment { color rgb<1.0, 1.0, 1.0> }
  finish { ambient 0.25 diffuse 1.0 }
}

mesh {
  triangle { <100.000000,100.000000,0.000000>,<100.000000,0.000000,0.000000>,<0.000000,0.000000,0.000000> texture { MQODefault } }
  triangle { <100.000000,100.000000,0.000000>,<0.000000,0.000000,0.000000>,<0.000000,100.000000,0.000000> texture { MQODefault } }
}


