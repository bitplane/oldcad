#! /usr/bin/env python

from lightflowPM import *

s = scene()

s.lightOn( s.newLight( "point", [ "position", vector3( 5.000, 5.000, -5.000 ), "color", vector3( 300.000, 300.000, 300.000 ) ] ) )

plastic = s.newMaterial( "standard", [ "ka", vector3( 0.553, 0.104, 0.398 ), "kc", vector3( 0.5, 0.5, 0.5 ), "kd", 0.5, "km", 0.1 ] )
s.materialBegin( plastic )
p = vector3array()
p.setSize( 4 * 4 )
del p
s.materialEnd()

plastic = s.newMaterial( "standard", [ "ka", vector3( 0.553, 0.104, 0.398 ), "kc", vector3( 0.5, 0.5, 0.5 ), "kd", 0.5, "km", 0.1 ] )
s.materialBegin( plastic )
p = vector3array()
p.setSize( 4 * 4 )
del p
s.materialEnd()

saver = s.newImager( "tga-saver", [ "file", "everything.tga" ] )

s.imagerBegin( saver )

camera = s.newCamera( "pinhole", [ "eye", vector3(0.000, 5.000, 20.000 ), "aim", vector3( 0.000, 0.000, -0.000 ), "up" ,vector3(0.000, 0.970, -0.243 ),"fov",0.533] )

s.imagerEnd()

s.render( camera, 320, 240 )
