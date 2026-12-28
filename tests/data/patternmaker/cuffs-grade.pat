
// Created by Version 7.5.2.3

object current_object;
point current_point;
selection current_selection;

object group_obj[6];

GroupObject0()
{
  LoadObject0();
  group_obj[3]=current_object;
}


GroupObject1()
{
  LoadObject1();
  group_obj[4]=current_object;
}


GroupObject2()
{
  if (is_function("version") == 1)
    {
   current_object=newobject("TEXT","Cuff A",0,0.32,0.32,"PatternMaker",16777216,"NONE","SOLID_LINE",1);
    }
  else
    {
   current_object=newobject("TEXT","Cuff A",0,0.32,0.32,"PatternMaker","USELAYERCOLOR","NONE","SOLID_LINE",1);
    }
  addpoint(2,2.65,"LINE");

  group_obj[5]=current_object;
}


GroupObject3()
{
  LoadObject3();
  group_obj[0]=current_object;
}


GroupObject4()
{
  LoadObject4();
  group_obj[1]=current_object;
}


GroupObject5()
{
  if (is_function("version") == 1)
    {
   current_object=newobject("TEXT","Cuff B",0,0.32,0.32,"PatternMaker",16777216,"NONE","SOLID_LINE",1);
    }
  else
    {
   current_object=newobject("TEXT","Cuff B",0,0.32,0.32,"PatternMaker","USELAYERCOLOR","NONE","SOLID_LINE",1);
    }
  addpoint(10,2.65,"LINE");

  group_obj[2]=current_object;
}

  LoadGroup2()
{
  current_selection=newselection("OBJECT");
  select(current_selection,group_obj[0]);
  select(current_selection,group_obj[1]);
  select(current_selection,group_obj[2]);
group(current_selection);
  deselect(current_selection);
  name_group(group_obj[0],"Cuff B");
  }

  LoadGroup1()
{
  current_selection=newselection("OBJECT");
  select(current_selection,group_obj[3]);
  select(current_selection,group_obj[4]);
  select(current_selection,group_obj[5]);
group(current_selection);
  deselect(current_selection);
  name_group(group_obj[3],"Cuff A");
  }


LoadObject0()
{
  if (is_function("version") == 1)
    {
   current_object=newobject("POLY", 16777216,"NONE","SOLID_LINE",0,2);
    }
  else
    {
   current_object=newobject("POLY", "USELAYERCOLOR","NONE","SOLID_LINE",0,2);
    }
  addpoint(0,0,"LINE");
  addpoint(6,0,"LINE");
  current_point=addpoint(6,2,"LINE");
  name_point(current_point,"Match");
  current_point=addpoint(6,3,"XARC_START");
  addarrow(current_point,current_object,0.25,0.125,"Cuff end");
  arrow_break(current_point,3,0.375,0.25);
  addpoint(6,4,"XARC_CORNER");
  addpoint(5,4,"LINE");
  addpoint(0,4,"LINE");
  name_object(current_object,"Cuff A cut");
}


LoadObject1()
{
  if (is_function("version") == 1)
    {
   current_object=newobject("POLY", 16777216,"NONE","SOLID_LINE",1,1);
    }
  else
    {
   current_object=newobject("POLY", "USELAYERCOLOR","NONE","SOLID_LINE",1,1);
    }
  addpoint(1,2,"LINE");
  addpoint(1.4,2.2,"LINE");
  addpoint(1,2,"LINE");
  addpoint(1.4,1.8,"LINE");
  addpoint(1,2,"LINE");
  addpoint(5,2,"LINE");
  addpoint(4.6,2.2,"LINE");
  addpoint(5,2,"LINE");
  addpoint(4.6,1.8,"OPEN");
  name_object(current_object,"Grainline");
}


LoadObject3()
{
  if (is_function("version") == 1)
    {
   current_object=newobject("POLY", 16777216,"NONE","SOLID_LINE",0,2);
    }
  else
    {
   current_object=newobject("POLY", "USELAYERCOLOR","NONE","SOLID_LINE",0,2);
    }
  addpoint(8,0,"LINE");
  addpoint(14,0,"LINE");
  addpoint(14,4,"LINE");
  addpoint(9,4,"XARC_START");
  addpoint(8,4,"XARC_CORNER");
  addpoint(8,3,"LINE");
  current_point=addpoint(8,2,"LINE");
  name_point(current_point,"Match");
  name_object(current_object,"Cuff B cut");
}


LoadObject4()
{
  if (is_function("version") == 1)
    {
   current_object=newobject("POLY", 16777216,"NONE","SOLID_LINE",1,1);
    }
  else
    {
   current_object=newobject("POLY", "USELAYERCOLOR","NONE","SOLID_LINE",1,1);
    }
  addpoint(9,2,"LINE");
  addpoint(9.4,2.2,"LINE");
  addpoint(9,2,"LINE");
  addpoint(9.4,1.8,"LINE");
  addpoint(9,2,"LINE");
  addpoint(13,2,"LINE");
  addpoint(12.6,2.2,"LINE");
  addpoint(13,2,"LINE");
  addpoint(12.6,1.8,"OPEN");
  name_object(current_object,"Grainline");
}

main()
{
  GroupObject0();
  GroupObject1();
  GroupObject2();
  GroupObject3();
  GroupObject4();
  GroupObject5();
  LoadGroup2();
  LoadGroup1();
  if (is_function("version") == 1)
    {
    set_layer(0,"ON","Cut",12582912);
    set_layer(1,"ON","Markings",192);
    set_layer(2,"ON","Layer2",12632064);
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
    set_layer(1,"ON","Markings","RED");
    set_layer(2,"ON","Layer2","CYAN");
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
  origin(-2,-3);
  scale(50);
  marker_area("OFF");
  marker_origin(0,0);
  marker_width(36);
  marker_fabric("Fabric name");
  marker_style("Style name");
  marker_notes(0, "");
  marker_notes(1, "");
  marker_notes(2, "");
}
