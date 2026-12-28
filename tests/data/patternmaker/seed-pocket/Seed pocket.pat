
// Created by Version 7.5.2.3

object current_object;
point current_point;
selection current_selection;


LoadObject0()
{
  if (is_function("version") == 1)
    {
   current_object=newobject("POLY", 16777216,"NONE","DASHED_LINE",1,1);
    }
  else
    {
   current_object=newobject("POLY", "USELAYERCOLOR","NONE","DASHED_LINE",1,1);
    }
  addpoint(0,6.5,"LINE");
  addpoint(0,1.25,"XARC_START");
  addpoint(0,0,"XARC_CORNER");
  addpoint(1.25,0,"LINE");
  addpoint(6.75,0,"XARC_START");
  addpoint(8,0,"XARC_CORNER");
  addpoint(8,1.25,"LINE");
  addpoint(8,6.5,"OPEN");
  name_object(current_object,"Finished stitch line");
}


LoadObject1()
{
  if (is_function("version") == 1)
    {
   current_object=newobject("POLY", 16777216,"NONE","DASHED_LINE",1,1);
    }
  else
    {
   current_object=newobject("POLY", "USELAYERCOLOR","NONE","DASHED_LINE",1,1);
    }
  addpoint(0,6.5,"LINE");
  addpoint(8,6.5,"OPEN");
  name_object(current_object,"Finished mouth");
}


LoadObject2()
{
  if (is_function("version") == 1)
    {
   current_object=newobject("POLY", 16777216,"NONE","DOTTED_LINE",1,1);
    }
  else
    {
   current_object=newobject("POLY", "USELAYERCOLOR","NONE","DOTTED_LINE",1,1);
    }
  addpoint(-0.5,7,"LINE");
  addpoint(8.5,7,"OPEN");
  name_object(current_object,"First hem fold");
}


LoadObject3()
{
  if (is_function("version") == 1)
    {
   current_object=newobject("POLY", 16777216,"NONE","SOLID_LINE",2,1);
    }
  else
    {
   current_object=newobject("POLY", "USELAYERCOLOR","NONE","SOLID_LINE",2,1);
    }
  addpoint(4,1,"LINE");
  addpoint(4,4.4,"LINE");
  addpoint(3.83,4.12,"LINE");
  addpoint(4,4.4,"LINE");
  addpoint(4.17,4.12,"OPEN");
  name_object(current_object,"Grainline");
}

main()
{
  LoadObject0();
  LoadObject1();
  LoadObject2();
  LoadObject3();
  if (is_function("version") == 1)
    {
   current_object=newobject("TEXT","SEED POCKET",0,0.29,0.29,"PatternMaker",16777216,"NONE","SOLID_LINE",2);
    }
  else
    {
   current_object=newobject("TEXT","SEED POCKET",0,0.29,0.29,"PatternMaker","USELAYERCOLOR","NONE","SOLID_LINE",2);
    }
  addpoint(0.85,5.28,"LINE");

  if (is_function("version") == 1)
    {
   current_object=newobject("TEXT","CUT 1",0,0.21,0.21,"PatternMaker",16777216,"NONE","SOLID_LINE",2);
    }
  else
    {
   current_object=newobject("TEXT","CUT 1",0,0.21,0.21,"PatternMaker","USELAYERCOLOR","NONE","SOLID_LINE",2);
    }
  addpoint(0.85,4.82,"LINE");

  if (is_function("version") == 1)
    {
   current_object=newobject("TEXT","GRAIN",0,0.18,0.18,"PatternMaker",16777216,"NONE","SOLID_LINE",2);
    }
  else
    {
   current_object=newobject("TEXT","GRAIN",0,0.18,0.18,"PatternMaker","USELAYERCOLOR","NONE","SOLID_LINE",2);
    }
  addpoint(4.25,1.24,"LINE");

  if (is_function("version") == 1)
    {
   current_object=newobject("TEXT","FIRST FOLD",0,0.18,0.18,"PatternMaker",16777216,"NONE","SOLID_LINE",1);
    }
  else
    {
   current_object=newobject("TEXT","FIRST FOLD",0,0.18,0.18,"PatternMaker","USELAYERCOLOR","NONE","SOLID_LINE",1);
    }
  addpoint(0.85,6.65,"LINE");

  if (is_function("version") == 1)
    {
   current_object=newobject("TEXT","FINISHED MOUTH",0,0.18,0.18,"PatternMaker",16777216,"NONE","SOLID_LINE",1);
    }
  else
    {
   current_object=newobject("TEXT","FINISHED MOUTH",0,0.18,0.18,"PatternMaker","USELAYERCOLOR","NONE","SOLID_LINE",1);
    }
  addpoint(0.85,6.11,"LINE");

  if (is_function("version") == 1)
    {
   current_object=newobject("DIM", 16777216,"A","SOLID_LINE",2);
    }
  else
    {
   current_object=newobject("DIM", "USELAYERCOLOR","A","SOLID_LINE",2);
    }
  addpoint(0,6.5,"LINE");
  addpoint(8,6.5,"LINE");
  addpoint(4,8.03,"LINE");

  if (is_function("version") == 1)
    {
   current_object=newobject("DIM", 16777216,"A","SOLID_LINE",2);
    }
  else
    {
   current_object=newobject("DIM", "USELAYERCOLOR","A","SOLID_LINE",2);
    }
  addpoint(0,0,"LINE");
  addpoint(0,6.5,"LINE");
  addpoint(-1.38,3.25,"LINE");

  if (is_function("version") == 1)
    {
   current_object=newobject("POLY", -1,"NONE","SOLID_LINE",0,2);
    }
  else
    {
   current_object=newobject("POLY", "USELAYERCOLOR","NONE","SOLID_LINE",0,2);
    }
  addpoint(-0.5,7.5,"LINE");
  addpoint(-0.5,1.24439,"LINE");
  addpoint(-0.498364,1.17148,"LINE");
  addpoint(-0.49308,1.09312,"LINE");
  addpoint(-0.484287,1.01507,"LINE");
  addpoint(-0.472001,0.937503,"LINE");
  addpoint(-0.456247,0.86056,"LINE");
  addpoint(-0.437056,0.784402,"LINE");
  addpoint(-0.414469,0.709181,"LINE");
  addpoint(-0.388529,0.63505,"LINE");
  addpoint(-0.359289,0.562157,"LINE");
  addpoint(-0.326809,0.490649,"LINE");
  addpoint(-0.291153,0.42067,"LINE");
  addpoint(-0.252393,0.352362,"LINE");
  addpoint(-0.210608,0.285861,"LINE");
  addpoint(-0.165882,0.221302,"LINE");
  addpoint(-0.118304,0.158814,"LINE");
  addpoint(-0.0679699,0.0985244,"LINE");
  addpoint(-0.014982,0.0405533,"LINE");
  addpoint(0.0405533,-0.014982,"LINE");
  addpoint(0.0985244,-0.0679699,"LINE");
  addpoint(0.158814,-0.118304,"LINE");
  addpoint(0.221302,-0.165882,"LINE");
  addpoint(0.285861,-0.210608,"LINE");
  addpoint(0.352362,-0.252393,"LINE");
  addpoint(0.42067,-0.291153,"LINE");
  addpoint(0.490649,-0.326809,"LINE");
  addpoint(0.562157,-0.359289,"LINE");
  addpoint(0.63505,-0.388529,"LINE");
  addpoint(0.709181,-0.414469,"LINE");
  addpoint(0.784402,-0.437056,"LINE");
  addpoint(0.86056,-0.456247,"LINE");
  addpoint(0.937503,-0.472001,"LINE");
  addpoint(1.01507,-0.484287,"LINE");
  addpoint(1.09312,-0.49308,"LINE");
  addpoint(1.17148,-0.498364,"LINE");
  addpoint(1.24439,-0.5,"LINE");
  addpoint(6.75561,-0.5,"LINE");
  addpoint(6.82852,-0.498364,"LINE");
  addpoint(6.90688,-0.49308,"LINE");
  addpoint(6.98493,-0.484287,"LINE");
  addpoint(7.0625,-0.472001,"LINE");
  addpoint(7.13944,-0.456247,"LINE");
  addpoint(7.2156,-0.437056,"LINE");
  addpoint(7.29082,-0.414469,"LINE");
  addpoint(7.36495,-0.388529,"LINE");
  addpoint(7.43784,-0.359289,"LINE");
  addpoint(7.50935,-0.326809,"LINE");
  addpoint(7.57933,-0.291153,"LINE");
  addpoint(7.64764,-0.252393,"LINE");
  addpoint(7.71414,-0.210608,"LINE");
  addpoint(7.7787,-0.165882,"LINE");
  addpoint(7.84119,-0.118304,"LINE");
  addpoint(7.90148,-0.0679699,"LINE");
  addpoint(7.95945,-0.014982,"LINE");
  addpoint(8.01498,0.0405533,"LINE");
  addpoint(8.06797,0.0985244,"LINE");
  addpoint(8.1183,0.158814,"LINE");
  addpoint(8.16588,0.221302,"LINE");
  addpoint(8.21061,0.285861,"LINE");
  addpoint(8.25239,0.352362,"LINE");
  addpoint(8.29115,0.42067,"LINE");
  addpoint(8.32681,0.490649,"LINE");
  addpoint(8.35929,0.562157,"LINE");
  addpoint(8.38853,0.63505,"LINE");
  addpoint(8.41447,0.709181,"LINE");
  addpoint(8.43706,0.784402,"LINE");
  addpoint(8.45625,0.86056,"LINE");
  addpoint(8.472,0.937503,"LINE");
  addpoint(8.48429,1.01507,"LINE");
  addpoint(8.49308,1.09312,"LINE");
  addpoint(8.49836,1.17148,"LINE");
  addpoint(8.5,1.24439,"LINE");
  addpoint(8.5,7.5,"LINE");

  if (is_function("version") == 1)
    {
    set_layer(0,"ON","Cut",12582912);
    set_layer(1,"ON","Stitch and folds",192);
    set_layer(2,"ON","Grain and sizes",0);
    set_layer(3,"ON","Layer3",192);
    set_layer(4,"ON","Layer4",12583104);
    set_layer(5,"ON","Layer5",32896);
    set_layer(6,"ON","Layer6",12632256);
    set_layer(7,"ON","Layer7",8421504);
    set_layer(8,"ON","Layer8",16711680);
    set_layer(9,"ON","Layer9",65280);
    set_layer(10,"ON","Layer10",16776960);
    set_layer(11,"ON","Layer11",255);
    set_layer(12,"ON","Layer12",16711935);
    set_layer(13,"ON","Layer13",65535);
    set_layer(14,"ON","Layer14",16777215);
    set_layer(15,"ON","Layer15",12582912);
    set_layer(16,"ON","Layer16",49152);
    set_layer(17,"ON","Layer17",12632064);
    set_layer(18,"ON","Layer18",192);
    set_layer(19,"ON","Layer19",12583104);
    set_layer(20,"ON","Layer20",32896);
    set_layer(21,"ON","Layer21",12632256);
    set_layer(22,"ON","Layer22",8421504);
    set_layer(23,"ON","Layer23",16711680);
   color("USELAYERCOLOR");
    }
  else
    {
    set_layer(0,"ON","Cut","BLUE");
    set_layer(1,"ON","Stitch and folds","RED");
    set_layer(2,"ON","Grain and sizes","USELAYERCOLOR");
    set_layer(3,"ON","Layer3","RED");
    set_layer(4,"ON","Layer4","MAGENTA");
    set_layer(5,"ON","Layer5","BROWN");
    set_layer(6,"ON","Layer6","LIGHTGRAY");
    set_layer(7,"ON","Layer7","DARKGRAY");
    set_layer(8,"ON","Layer8","LIGHTBLUE");
    set_layer(9,"ON","Layer9","LIGHTGREEN");
    set_layer(10,"ON","Layer10","LIGHTCYAN");
    set_layer(11,"ON","Layer11","LIGHTRED");
    set_layer(12,"ON","Layer12","LIGHTMAGENTA");
    set_layer(13,"ON","Layer13","YELLOW");
    set_layer(14,"ON","Layer14","WHITE");
    set_layer(15,"ON","Layer15","BLUE");
    set_layer(16,"ON","Layer16","GREEN");
    set_layer(17,"ON","Layer17","CYAN");
    set_layer(18,"ON","Layer18","RED");
    set_layer(19,"ON","Layer19","MAGENTA");
    set_layer(20,"ON","Layer20","BROWN");
    set_layer(21,"ON","Layer21","LIGHTGRAY");
    set_layer(22,"ON","Layer22","DARKGRAY");
    set_layer(23,"ON","Layer23","LIGHTBLUE");
   color("USELAYERCOLOR");
    }

  pattern("NONE");
	 line("SOLID_LINE");
  grid("OFF");
  origin(-6.4,-1);
  scale(62);
  marker_area("OFF");
  marker_origin(0,0);
  marker_width(36);
  marker_fabric("Fabric name");
  marker_style("Style name");
  marker_notes(0, "");
  marker_notes(1, "");
  marker_notes(2, "");
}
