# Using 3D Landscape 1.0 (Books That Work, Windows 3.1, 1994)

[![A yard with a shade tree](pictures/landscape-3d-btw.png)](https://youtu.be/dQSL9_KIDQ4)

3D Landscape is a garden and yard design program published by Books That Work. It has two halves:

- the **Landscape Designer**, where you draw your yard from above, plant it from a library of 437
  plants, shape the ground, look at it in 3D, cast shadows and get a priced list of materials;
- the **How-To Guide**, an illustrated electronic book on designing and building a landscape, with
  calculators (the program calls them Estimators) and a directory of toll-free numbers.

The About box reads "Landscape 1.0, Copyright 1994, Books That Work, Created using StarView".
Drawings are saved as `.lnd` files. There is no import or export.

There's a [film of drawing a shade tree for the supper table](https://youtu.be/dQSL9_KIDQ4) in it.

## Read this first

- **Return saves over your file.** New, Open and Exit ask "Save changes before ...?" with **Yes**
  as the default button. If you have been experimenting (a Tilt, a Reset, a deletion), answer
  **No**, or use File > Save As under another name first.
- **Delete cannot be undone**, and there is no Undo command. Cut (Ctrl+X) keeps the item on the
  clipboard. File > Revert to Saved takes you back to the last save.
- **Slope > Reset flattens the whole yard at once**, without asking.
- **The installer can stop at 71%.** See below.
- The program was made for **256 colours**. With 16 it warns you and then works.

## Running it today

It is a Windows 3.1 program. It runs in **DOSBox-X** with Windows 3.1 installed inside it
(`machine=svga_s3`, 32 MB of memory, a 486 CPU), using the Windows display driver **Super VGA
(800x600, 16 colors)**. At each start a box headed "Too Few Colors: 16" says the program was
developed for 256 colours and "WILL more or less work with your current setup". Press Enter.

Use the 16-colour setting in DOSBox-X: with a 256-colour Windows setup there, the program started
without the warning but did not repaint the background of the plan, so old windows showed through.

The help asks for an IBM-compatible PC, Windows 3.1, 4 MB of RAM (8 MB is better), a mouse, and
15 MB of disk for the floppy version or 5 MB for the CD version. A sound card is optional.

## Installing

The floppy version is five disks. Either swap them when asked, or copy the contents of all five
into one folder and use that as drive A:.

1. In Program Manager choose File > Run and type `A:\SETUP.EXE`.
2. Press **Continue**, keep the folder `C:\BTW`, and press **Continue** again. It can take about
   ten minutes under DOSBox-X.
3. **The 71% trap.** Setup may stop with "Could not open the file named:
   'C:\~MSSTFQF.T\LDCMPBMP.EXE'". Its temporary folder `C:\~MSSTFQF.T` has become read-only.
   Make it writable (under DOSBox-X, in the host folder that serves as C:, for example
   `chmod u+w '~MSSTFQF.T'`) and press **Retry**.

You get a Program Manager group **Books That Work** with a **3D Landscape** icon. The program is in
`C:\BTW\3DLAND`.

## Starting and leaving

Double-click the icon. On the title page, click the leaf marked **Designer**. The first time, a
sample plan is on screen as "Untitled": choose File > New for an empty yard. Later the program
opens the drawing you saved last.

File > Exit (Alt+F4) closes the Designer and leaves you in the How-To Guide. Close that with
**Exit** on its Contents page, or double-click the box in its upper left corner.

## The screen

- **Menu bar:** File, Edit, View, Options, How-To, Help.
- **Buttons, top left:** Top View, 3D View, Slope; How-To Guide; Zoom In, Zoom Out; Materials
  Estimator, Plant Selector, Shadow Caster, Growth Over Time.
- **Spiral binder, left:** the items you can place, on ten tabbed pages: Lot, House, Trees, Shrubs,
  Plants, Project, Struct, Utility, Other, Tools.
- **Canvas:** the rectangle is your plot. A new program starts with 80 ft of length (top to bottom)
  by 100 ft of width.
- **Status bar:** says in red what the mouse will do, and gives measurements while you draw.

Balloon help pops up when the mouse rests on something. Help > Balloon Help turns it off for the
session.

## A first drawing

1. File > New. Options > Landscape Size: type the **Length** and **Width** of your yard, OK. When
   asked "Adjust top view grid spacing?", answer Yes to make the plan's grid match the one used in
   Slope and 3D views. Options > Show Grid.
2. **House** tab: click the House picture, then drag a rectangle on the plot. Drag the **Door**,
   **Window** and **Steps** pictures onto the edge of the house.
3. **Project** tab: click **Patio** and drag a rectangle next to the house. Click **Fence** and
   drag a line along the back of the yard.
4. Press **Plant Selector** > Find By Name... (or Find By Attributes...), pick a tree, press OK,
   and click where it should stand.
5. Double-click the patio. Choose its **Type** and press **Materials List ...** to see what it
   takes to build.
6. Press **3D View** and turn the camera with the arrows. Press **Top View** to go back.
7. Press **Materials Estimator** for the priced list of everything.
8. File > Save (Ctrl+S). The first time, this opens Save As: type a name of up to eight letters.

## Placing and editing items

### Ways to place

- **Click the picture, then click the plot:** the item arrives at its standard size.
- **Click the picture, then drag on the plot:** you set the size or length as you draw. Lines
  (fence, hedge, wall and so on) are drawn from end to end, areas as rectangles.
- **Drag the picture from the binder onto the plot** ("tear a copy off").
- **Double-click the picture** to keep the tool: a push pin appears on it and every click places
  another. Click the picture again to stop. While pinned, a stray click outside the plot rectangle
  places an item there too.

Windows, doors, steps, garage doors and downspouts must go on a house or garage. Elsewhere you get
"No house is close enough to attach this item to." They slide along the wall and move
with the building in the file.

### Selecting and moving

- Click to select. Black handles appear. **Shift-click** adds more items; then drag any of them to
  move all. Edit > Select All (Ctrl+A) takes everything.
- Drag an item to move it. Hold Shift while dragging to move only straight across or straight up
  and down.
- To reach an item under a large tree, move the tree aside, or Shift-click several times on the
  lower item until only it is selected.

### Shaping

- **Square handle:** drag to stretch that corner or end.
- **Round handle** in the middle of a side (labelled "Split"): drag it out and the side becomes two
  sides with a new corner. Split again and again to make curves. It works on areas such as
  patios and on lines.
- **An edge** between handles: drag to move the whole side without bending it. A coloured
  square shows when a corner is at 90 degrees.
- To draw a curved border, curve the wall or edging first and then the lawn to match.

### Locking, new and existing

Tick **Locked** in an item's inspector and it cannot be moved, reshaped or deleted until you untick
it. Tick **Existing Item** for things already in your yard, or select several and use
Edit > Mark as New/Existing..., which asks "Do you want to mark all the selected items as new or
existing?" (buttons New, Existing, Cancel). Everything you place starts as new. The Materials
Estimator uses this.

## The binder, page by page

| Page | Items |
|---|---|
| Lot | Prop. Line, Road, Sidewalk, Driveway |
| House | House, Steps, Window, Door, Garage, Garage Door, Downspout |
| Trees | Round, Pyramidal, Oval, Irregular, Weeping, Broad-spreading, Vase, Columnar |
| Shrubs | Mounded, Round, Vase, Prostrate, Arching, Trailing, Horizontal, Pyramidal |
| Plants | Vine, Hedge, Ground Cover, Lawn |
| Project | Retaining Wall, Patio, Walkway, Stairs, Fence, Gate, Wall, Raised Bed, Edging |
| Struct | Shed, Trellis, Arbor, Gazebo, Deck, Pool, Planter, Bench |
| Utility | Overhead Line, Buried Line, Meter, Drain, Light, Sprinkler |
| Other | Fountain, Pond, Boulder, Furniture, BBQ, Plant Bed |
| Tools | Note, Arrow, Bubble, Compass, Tape Measure |

Trees and shrubs start as "Generic" plants of that shape. The program's advice is to design with
shapes first and choose species later.

For a gate in a fence or wall, draw two separate fences or walls with the gate between them.

### The Tools page

- **Note:** asks "Enter the text of the note" and puts the text on the plan.
- **Arrow:** a pointer of any length, for wind, drainage and the like.
- **Bubble:** an oval to ring an area.
- **Compass:** marks north. Drag the handle at the needle's tip to aim it. Only one per
  drawing. Without one, the top of the screen is north.
- **Tape Measure:** drag from one point to another and a box gives the length (for example
  "Length: 44' 8\""). It leaves nothing on the plan.

## Inspectors

Double-click an item (or select it and press Enter, or Edit > Inspect Item...). Press **OK** to
keep changes or **Cancel** to drop them. Use the buttons: Escape closes only some of these boxes.
In a box with a **Type** list, typing a letter changes the type.

Most inspectors have **Existing Item**, **Locked**, **Notes...** (a one-line "Edit Notes" box) and
**How-To**. How-To is a press-and-hold menu: hold the mouse button on it, slide to a topic and let
go. The Patio's offers "Patios", "How Big to Make It?", "How to Buy Materials" and "Help".

| Item | What the inspector holds (with the usual starting values) |
|---|---|
| House, Garage, Shed | Area, Perimeter, Height (house and garage 8', shed 6'), Wall Color..., Roof Color... (the Windows colour box) |
| Door, Window, Steps, Downspout, Garage Door, Arrow, Bubble, Compass | None: "Nothing happening here, please move on." |
| Property Line | Perimeter |
| Road, Sidewalk, Driveway, Pool, Pond, Lawn, Plant Bed | Area, Perimeter |
| Deck, Arbor, Bench, Planter | Area, Perimeter, Height (deck 3', arbor 8', bench 1.5', planter about 0.65') |
| Patio | Type (Concrete, Brick, Stone), Area, Materials List |
| Walkway | Type, Area, Materials List |
| Raised Bed | Type (Wood ...), Height about 1.2', Area, Materials List |
| Stairs | Type (Landscape Timber ...), Height, Materials List |
| Retaining Wall | Type (Gravity-Stack Concrete ...), Height 3', Width 1', Materials List |
| Wall | Type (Brick ...), Height 3', Width 1', Length, Materials List |
| Edging | Type (Brick ...), Height .25', Width .66', Length, Materials List |
| Fence, Gate | Type (Picket, Wood ...), Height 4', Length, Materials List |
| Trellis | Type (Wooden ...), Height 7', Length, Materials List |
| Gazebo, Fountain, Boulder, Light, Drain, Meter, Furniture, BBQ | Size: Width, Length, Height (gazebo 12 x 12 x 12, fountain 3 x 3 x 4, boulder 2 x 2 x 1, light .75 x .75 x 1.5, drain and meter 2 x 1.5 x .75, furniture 6 x 6 x 4, BBQ 2 x 2 x 3), Height Above Ground, Area, Perimeter |
| Sprinkler | Range 15', Sweep, location X and Y, Existing Sprinkler |
| Overhead Line, Buried Line | Length |

**Decks:** to stand furniture on a deck, set the furniture's Height Above Ground to the deck's
height.

**Sprinklers:** the circle shows what is watered. To water only part of a circle, select the
sprinkler and drag the small square on the top edge counterclockwise; a second square appears and
you can move either one. Drag a square in or out to change the range.
View > Show Sprinkler Coverage hides the hatching.

## Plants

### Tree and shrub inspector

Shows the common and Latin name, two pictures, and:

- **Width**, **Height**, **Age**;
- **Set Size to Default** (a typical size; the age box keeps its number) and **Set Size from Age** (type an age first);
- **Price** (a generic tree starts at $50.00, a shrub at $30.00);
- **Existing Plant** (used by Materials Estimator), **Locked**;
- **Select Plant...** (the library), **Detailed Info...**, **Your Notes...**, How-To.

### Hedge, vine and ground cover inspector

These are rows or patches of many plants. The box shows Common Name(s) and Botanical Name, the
**Actual, Typical and Mature** width and height of one plant, the **Spacing**, Price per Plant and
Total Price, the total length or area, and Find By Name..., Find All..., Find by Attributes....
Generic hedges start as 4' x 4' plants 3' apart at $30 each; vines and ground cover cost $5 a
plant. To plant a row of anything, draw a Hedge and then change its species and spacing.

### Plant Selector

Open it with the button, or with Select Plant... in an inspector (where you can also limit the
search to that shape). It asks "What type of search would you like?":

- **Find By Name...:** type all or part of a name ("rose" finds 23 plants) and tick the types to
  search: Tree, Shrub, Vine, Ground Cover. Common and Latin names work.
- **Find All...:** all 437 plants, in order of Latin name.
- **Find By Attributes...:** Type, Shape, Deciduous, Usage, Height, Sunlight, Water Prefs, Flower
  Color, Flower Season, Maintenance, each "Any" to begin with. "Number of matching Plants" updates
  as you choose (Type = Tree gives 163).
- **Limit Search to Local Conditions** (ticked by default) and **Local Conditions...**.

**Local conditions** (in the attribute search, press Local Conditions >>): Hardiness Zone, Soil pH
(Acid, Neutral, Alkaline), Soil Type (Clay, Loam, Sand), Soil Attributes (Organic, Well Drained,
Poorly Drained, Moist, Dry). **Zone Map...** shows the USDA zones of North America: click where
you live and the box under the map gives the zone and its lowest temperature (for example "4",
-30 to -20 deg. F), then OK. In 16 colours, neighbouring zones share colours (2 and 3, 5 and 6,
7 and 8, 9 and 10), so read the number. Trees for zone 4 narrow 163 to 40.

**Plant Library Results** lists the matches. The one highlighted is described below: mature size,
use, hardiness zones, flowers, sunlight, water, soil, maintenance, a description with maintenance
notes, and pictures from above and from the side. **OK** takes it: the matching tool is selected,
so click on the plot to plant it. The program then uses that species for further plants of the same
shape. **Search Again...** goes back, **Cancel** closes. Escape does not close this box.

If nothing matches, set some attributes back to "Any".

## Looking at the yard

### View menu

| Command | Effect |
|---|---|
| Top View, 3D View, Slope View | the three views (same as the buttons) |
| Zoom In, Zoom Out, Zoom to Fit Page | scale of the drawing |
| Show Foliage | off: plants are plain circles, and drawing is faster |
| Show Utilities | off: utility lines and fittings are hidden (a sprinkler's circle stays) |
| Show Tools | off: notes, arrows, bubbles and compass are hidden |
| Show Labels | names each item on the plan (off at first) |
| Show Shadows | the small shadows under trees and buildings |
| Show Sprinkler Coverage | off: a sprinkler is just a dot |

### 3D View

The **Rotate Camera** panel has four arrows: left and right swing round the yard, up and down
raise and lower your viewpoint. Zoom and the scroll bars work as usual. The Edit menu is
grey here.

**Slope Detail** draws the ground as a mesh that follows your grading. It is slower, and lawns and
other ground-hugging things take the shape of the mesh. On a sloping plot the program
offers it: "Suggestion: You can get a dramatically more realistic (albeit slower) rendition of the
ground by enabling slope detail in 3D view. Shall I enable it for you?"

### Slope View: shaping the ground

Slope View shows the plan in outline over a grid of heights; light is high and dark is low. The status bar gives the height under the mouse.

- **Grading:** choose **Dig**, **Fill** or **Smooth** and click or sweep over grid squares.
- **Height:** pick a level from +5' to -5', then paint it on. Beyond 5' the colour stays the same.
- **Tilt:** the four arrows each lower that side of the plot by about 10 inches per click, raising
  the opposite side. Use two for a diagonal slope.
- **Reset:** flat again, immediately.

You can move items in this view when Dig is not selected. The terrain does not show in
Top View.

### Shadow Caster

"Cast Shadows" with a **Date** (today, from the computer's clock), **Time** and **Latitude** (38 at
first). The shadows on the plan follow what you enter. **Over a Day** animates the day in
15-minute steps and **Over a Year** shows the chosen time on each day. North is taken
from your Compass. There are no shadows at night. Cancel returns the ordinary shadows. Each time you open it, the date
and time are today's again, not the ones you typed before.

### Growth Over Time

"Age plants by [5] years", then **Update Plant Ages** to see plants at that age, up to 100 years. **Exit** puts them back. It is a preview only and changes nothing in the drawing. To keep
a larger size, set it in the plant's inspector.

## Materials Estimator

Press the button for the whole drawing, or **Materials List ...** in a project's inspector for that
item alone. It lists each item and, with **Show Detail** ticked, everything needed to build it,
with the program's notes and cautions. Untick **Show Existing** to list only what you have to buy
or build.

Columns: Description, # (quantity), Units, Est. Price, Your Price, Subtotal, Notes. Click a line to
change **Your Price** (a box with arrows appears; the help also describes typing in it) or to write
a note. The note from an item's inspector appears in the Notes column. **OK** keeps your prices and
notes, **Cancel** drops them, **Print...** prints the list.

For example, a 291.2 sq. ft. concrete patio comes to $547.19 (ready-mix at $75 a cubic yard,
delivery, gravel, wire mesh, forms, nails, rebar and stakes), and 77' 10" of 4' picket fence to
$1379.78. Plants appear with their price; the house and garage are listed at $0.00. Prices are US
national averages of the time. Project lists can rest on assumed sizes, so check the
quantities against your own plan.

## Menus

**File:** New (Ctrl+N), Open... (Ctrl+O), Save (Ctrl+S), Save As..., Revert to Saved ("Ignore
changes and reload last saved version of file?"), Print... (Ctrl+P), Print Setup..., Exit (Alt+F4).

**Edit:** Cut (Ctrl+X), Copy (Ctrl+C), Paste (Ctrl+V), Delete (Del; the help says Backspace too),
Select All (Ctrl+A), Inspect Item... (Enter), Mark as New/Existing.... Pasted items appear where
the originals are.

**View:** see above.

**Options:** Landscape Size..., Show XY Location (the status bar gives the mouse position in feet
from the bottom left corner of the plot), Show Grid, Grid Spacing... ("Top View Grid Spacing",
5' at first), Play Sounds.

**How-To:** Contents, Previous Topic (back to the page you were reading), and chapters 1 to 8.

**Help:** Contents (the Designer's help), Tutorial (a guided practice session in a help window),
Balloon Help, About 3D Landscape....

## Files and printing

- Drawings are `*.lnd`, "3D Landscape Files", kept in `C:\BTW\3DLAND\BIN` unless you choose
  elsewhere. File names follow DOS rules. The program installs sample yards there, such as
  `FORMAL.LND` and `INFORML.LND`.
- A `.lnd` file is plain text. Its first line is `Landscape 1.0`, followed by settings (grid, plot
  size, latitude, soil, north, terrain heights) and one block for each item, measured in feet from
  the bottom left corner.
- **File > New** keeps the plot size, grid and label settings, the north direction, the latitude and
  the Local Conditions of the drawing before.
- **Print Setup...** is the usual Windows choice of printer, orientation, paper and source.
- **Print...** offers "Scale To Fit Page" or "Print To Scale:" 1, 1/2, 1/4, 1/8, 1/16, 1/32 or
  1/64 inch to the foot, and shows how many pages that takes. To get a file instead of paper,
  connect a Windows printer (a PostScript one, say) to the port `FILE:`.

## The How-To Guide

Open it with the **How-To Guide** button, the How-To menu or the How-To button of an inspector. It
runs in its own window; its **Designer** button brings you back.

### Getting around

- **Contents** lists the eight chapters, the five Estimators and the Survival Guide.
- The arrows at the top right turn pages (also the keyboard's left and right arrows).
- **BackTrack** returns to the last page (key B), **Contents** (key C),
  **Chapter** or **Main Topic** goes up a level, **Print** prints the page.
- **Search** offers Search (full text: type a word, then Go To a topic in the list of results),
  History and Glossary.
- Words in red give definitions. Small oval buttons and arrowheads open subtopics. Icons under the
  text open extra pop-ups such as tools, tips and related topics. Animations have video
  recorder controls.
- Chapter pages carry advertisements of the time. Press Escape to leave one.
- Many pages show a box "The picture could not be displayed because of an authoring error." It may
  cover a few words or topic names.

### The chapters

1. **Gallery of Ideas:** example yards (small city, formal, informal, for contemplation,
   terraced).
2. **Designing Your Landscape:** recording what you have (property lines, underground utilities,
   slope, drainage), slopes, deciding what you want, where and how big, sun and shade, screening,
   buffering noise and wind, artistic design, working with professionals.
3. **Preparing the Site:** easements and utility lines, protecting plants, clearing (moving shrubs,
   rocks, concrete, roots, stumps, lawn, debris), weeds, rough grading, drainage (French drain,
   catch basin, swales), erosion.
4. **Building Projects:** retaining walls, patios, walkways, stairs, fences, gates, garden walls,
   raised beds and edgings, in their various materials.
5. **Selecting Plants:** plant shapes, size, local conditions (cold, light, water, soil, pests),
   low maintenance, continual colour, texture, lawn grasses.
6. **Planting Techniques:** soil testing and improvement, buying plants, laying out beds, planting
   trees and shrubs, lawns from sod, seed, sprigs or plugs.
7. **Tools** ("Rental Tools" on Contents): renting, and the machines and hand tools worth renting.
8. **How to Buy Materials:** lumber, sand, gravel, concrete, brick, mortar, stone, blocks,
   drainage pipe, mulch, soil amendments, topsoil, and a delivery checklist.

Building codes and practice have changed since 1994. The program itself tells you to check local
rules and get permits.

### The Estimators

Open one from Contents, type into its boxes (some have up and down arrows) and read the result,
which follows your entries. Double-click a figure to replace it.

- **Concrete:** for a *Rectangular Hole* enter Length, Width and Depth, or for a *Circular Hole*
  Diameter and Depth, each in feet and inches. Press Tab after the last box. Choose the unit under
  "Amount of concrete": Cubic feet, Cubic yards, Pounds of dry mix, or 50, 60 or 90 lb bags.
  Example: 10 ft by 10 ft, 0 ft 4 in deep, gives 33.3 cubic feet, or 66.7 bags of 60 lb. It adds
  nothing for waste.
- **Screening for Privacy** ("Screen Height Calculator"): in the picture, enter how much higher the
  eyesore is than the spot you want to protect, your horizontal distance to the eyesore, and your
  distance to the planned screen. It gives the screen height needed.
- **Rough Grading** ("Cut-Fill Calculator", chapter 3): enter the length and width of the flat area
  you want, the depth of soil to cut and the total rise of the slope. Read Volume to Cut, Volume to
  Fill and the excess, in the unit you pick (from cubic feet to shovel swings and pickup loads).
  Aim for cut and fill to match. With a large unit a small amount may show as zero.
- **Choosing a Lawn Grass** ("Lawn Grass Selector"): tick what you need (tolerates heat, cold,
  drought or shade; establishes quickly; needs less mowing or little fertilizer; resists disease or
  wear). "Grass to plant" lists what fits; click one to read about it. Boxes that would leave no
  grass turn grey.
- **Improving the Soil** ("pH Ammendment Calculator", the program's spelling): set your soil's pH
  (4.0 to 8.5), Sand, Clay or Loam, and the area in square feet or acres. It gives the pounds of
  lime (as calcium carbonate) or of sulfur to add. Enter your product's equivalence figure from its
  label to get the amount of that product.

### Survival Guide: toll-free numbers

Pick a **category** (Agencies, Associations, Building Materials, Catalog Sales, Equipment,
Fertilizer & Soil, Garden Accessories, Irrigation & Drainage, Landscape Structures, Lighting,
On-Line Service, Tools, Weed & Pest Control), then a **specialty**. A window lists organisations
with telephone numbers and what they provide, with **Close**, **Copy** (to the clipboard) and
**Print** buttons. The numbers date from 1994.

## Troubles

| What you see | What to do |
|---|---|
| "Too Few Colors: 16" | Press Enter. The program works. |
| Setup stops at 71% | Make `C:\~MSSTFQF.T` writable, Retry. |
| Missing pictures, odd colours, parts not starting, no response | Short of memory: close other programs, enlarge Windows virtual memory, close the Guide or advertisements while designing, restart Windows. |
| Drawing is slow | Turn off Show Shadows, Show Foliage, Show Labels, Balloon Help and Slope Detail. |
| An item will not move | It may be Locked: double-click it and untick. |
| A click keeps placing things | A tool is pinned: click its picture again. |
