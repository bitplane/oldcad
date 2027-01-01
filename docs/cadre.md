# Using CADRE 1.02 (Windows 3.1, 1996)

[![A fan arm with its braces, shaking](pictures/cadre.png)](https://youtu.be/3XvsEhCByls)

CADRE is a Windows 3.1 program from CADRE Analytic that works out how a frame of beams bends under a
load, and how it vibrates. You type the joints, the beams, the supports and the loads. It draws the
frame, bends it, and lists the movements and forces. Its models are `.FEM` files.

These notes are from using version 1.02, from 1996. Things that were only read about, and not tried,
are marked *(not tried)*.

CADRE is shown here as an old program. Don't rely on it, or on this page, for something that has to
carry people. Ask a structural engineer.

There's a [film of drawing a workshop fan's arm that shakes, and bracing it](https://youtu.be/3XvsEhCByls) in it.

## Getting it

It's `cd102.zip` in `fea_str` of
[ASME's Mechanical Engineering Toolkit from 1997](https://discmaster.textfiles.com/browse/5610/ASME%27s%20Mechanical%20Engineering%20Toolkit%201997%20December.iso/fea_str/cd102.zip).
It's shareware for evaluation, and may be passed on whole and unchanged. In 1996 a licence was $62,
and businesses had to buy one within 30 days. Without a licence there's no DXF, no unit converter and
no tool for working out sections. The rest works, with saving and printing.

Each start tells you how many times you've evaluated it. Nothing had changed after 20.

## Starting it

Run `SETUP`, then CADRE. Accept the agreement. The first model you open or make brings one more
notice about registering. `CADRE.EXE C:\WORK\NAME.FEM` opens a model at once.

Under Wine, two things must be there. **A font called Arial:** without it the frame isn't drawn, and the
status bar says "Invalid property value". **A printer:** without one, Print Input and Print Results do
nothing, also when you only want to print to a file.

## How it sees a frame

- **Nodes** are the joints, each with a number and a place in X, Y and Z.
- **Elements** are straight beams between two nodes. A third node, the reference node, shows which way
  the beam is turned.
- **Bounds** are the supports. Each can hold a node in X, Y and Z, and against turning about them.
- **Loads** are forces and moments on nodes.

X runs to the right on the screen, Y up, and Z towards you. There's no gravity, so a load that pulls
down is a negative Y.

### Units

CADRE never asks for any. Use a set that belongs together, such as N and mm. Then stiffness is in
N/mm², moments are in N mm, and masses are in tonnes. Pounds and inches work too.

### Sections

It has no list of steels or sizes. Each beam needs four numbers that you work out first:

| Number | Is |
|---|---|
| AE | area times stiffness, E |
| EIy, EIz | bending stiffness about the beam's own y and z axes |
| JG | twisting stiffness |

The beam's y axis points to the side where the reference node is. So for a level beam with its
reference node straight above it, **EIz is the one that carries the weight.** For a bar that's *b*
wide and *h* high, it's E × b × h³ / 12.

For example, a steel bar 40 wide and 60 high, in N and mm, has AE 5.04E8, EIy 6.72E10, EIz 1.512E11 and
JG 6.1E10.

Only the direction of the reference node counts, not its distance. One node far above the frame does
for all level beams. Upright posts need another one, to the side.

There are three types of beam:

- **Straight.**
- **Tapered,** with four more numbers for the other end.
- **Pinned,** with four more numbers for how stiff the joints are: about y and z at the first node, then at
  the second. 0 turns freely, 1 is stiff, and anything between is a springy joint.

## Making a model

File, New takes you through the forms. Return goes from box to box.

1. Type a title without commas or quotes, and a file name.
2. **Nodes:** number, X, Y, Z. Add the reference nodes here too. Don't press Return after the last one.
3. **Elements:** origin node, axis node, reference node, type, and the four numbers. Press Define and
   give the section a name. For the next beam press Next, type its three nodes, press Assign and click
   the name.
4. **Bounds:** the node, then Free, Fixed or a number for each movement. All six fixed is a wall. X, Y
   and Z fixed is a hinge. A number pushes the node that far.
5. Choose Static for loads or Dynamic for vibration.
6. **Loads:** the node, three forces and three moments.

Press OK at the end of each form. Save with Ctrl+S once the frame appears.

This one is a beam fixed at one end, 1200 mm long, with 100 N on the other:

| Form | Type |
|---|---|
| Nodes | 1 at 0, 0, 0. 2 at 1200, 0, 0. 99 at 0, 1000, 0 |
| Elements | 1 to 2, reference 99, straight, with the four numbers of the steel bar above |
| Bounds | node 1, all fixed |
| Loads | node 2, -100 in Y |

Its end should go down 0.381 mm.

**A load along a beam** has to be shared out. Cut the beam into 8 and put a part on each node. **The
frame's own weight** isn't counted. Add it as loads.

In a truss with pinned beams, fix the turning of the joints, or there's nothing to hold them.

## Solving

Solve, Displacements shows the frame bent. The Displacement scroll bar makes the bend look larger. **The
picture is scaled to fit,** so a frame that's strong enough looks just as bent as one that's too weak. Read
the numbers under View:

- **Displacements** has the movement of each node.
- **Internal Loads** has the forces and moments at the ends of each beam.
- **Reactions** has the forces on the supports.

**Solve, Incr. Displacement** (static models) puts the load on in steps and asks how many. With 10 steps
and a small bend the result differed only in the seventh digit, and the end of the beam also moved a
little along the beam.

There are no stresses. For bending, divide the moment by the section modulus, which is b × h² / 6 for a
solid bar. Then compare that with what the material can take.

## Vibration

Choose Dynamic, or change to it with Edit, Operation. Instead of loads, give each node a mass and tick
the directions in which it can move.
**Tick X, Y and Z.** If the model had a load before, only the load's direction is ticked, and the other
swings are left out without a word. The mass can also have moments of inertia, and a centre away from
the node.

Solve, Vibrations asks how many modes to keep. The panel at the left shows the frequency in cycles per
second, and its scroll bar goes to the next mode. The button, or Ctrl+A, sets the frame swinging. If
nothing seems to move, it's swinging towards you: turn the frame.
On a modern computer it swings so fast that it looks like flicker.

Free Vibrations does the same for a frame that floats without supports.

**Equal frequencies can come out wrong.** The program's own notes warn of it, and one of its samples shows it.
A square post swings equally fast in two ways, so check such a model by hand.

## Looking at it

| To | Do |
|---|---|
| Turn the frame | the scroll bars Xrot, Yrot and Zrot |
| Move it, or come closer | Xd and Yd, or Zd |
| Take bigger steps | tick the small box without a name at the top right |
| Go back to the first view | ReSet |
| Show node numbers | Num. Supports are red and loads light blue |
| Use the whole window | Ctrl+T, and again to go back |

## Changing it

The forms under Edit bring back what you typed. Next and Back go through the pages, and New Page adds
one.

**To make beams stronger,** open Edit, Elements, then Library, Edit Library. Click the section, type the
new numbers and press OK. Then **choose Update All from the Library menu,** or the beams keep the old ones.

**Screen Edit** works with the mouse. Drag a rectangle round the frame first. Then click one end of a beam
with the left button and the other with the right, and split or delete it. The same two clicks on nodes
without a beam let you add one. It has no stiffness until you give it a section with Edit, Elements.
Nodes can be moved by dragging, in one of three flat views.

The Tools menu has more:

- **Sort Nodes, Sort Elements, Sort Bounds, Sort Loads** put a list in order of node numbers.
- **Re-Identify Nodes** asks for a first number and a step, and numbers all nodes anew.
- **Re-Order Nodes** opens the Bandwidth Manager: click a node to start from, press Go, then OK, and
  answer Yes to keep the new numbers.
- **Disable Autosort** stops the automatic sorting. Leave it alone (see Traps).
- **Merge** joins two models. Under Wine it stopped the program *(not tried)*.

## Files

| To | Do |
|---|---|
| Save or open a model | Ctrl+S, Ctrl+O |
| Save the results as text | Ctrl+V, a `.DTA` file with movements or frequencies |
| Print the model or a report to a text file | Ctrl+I or Ctrl+P, and tick Print to file |
| Save the picture as a bitmap | drag a rectangle over it |
| Write a DXF | needs a licence *(not tried)* |

## Traps

- **Printed results are empty unless you choose Select All,** in both of the windows that come first.
- Home and End jump to another page of a form, and lose what you just typed.
- Opening the last model from the bottom of the File menu throws away an unsaved one without asking.
- Screen Edit throws away the results. Solve again.
- A beam without stiffness gives "Division by zero in solver".
- The Save window doesn't take a folder in the name. Double-click the folder first.
- After Ctrl+T and back, the picture is squashed.
- The centre of a mass typed into a new model is ignored and the node's place is saved. Set it with
  Edit, Mass, and save again.
- **With Autosort disabled, answering No to "Sort Now?" gives wrong supports and loads.** If you typed
  the nodes out of order, the program then holds and loads other nodes than the ones you named.
- A deleted beam leaves its nodes and their loads behind, and the model then won't solve: "Improper
  node in load". Delete those loads too.
- File names are at most 8 characters, also for printed reports: "Name too long".
- Use a 32-bit Wine 9.0 if you can. CADRE ran in it for hours without a crash. In a Wine 11 with no
  32-bit side of its own, it often crashed when a file window opened. If you have to use that, save early.
  Two ways to open a model don't need that window: the command line, and its name at the bottom of the
  File menu.

## What it's good at

Small frames with simple loads: a bracket, a gantry, a roof truss, a table. Its sums are right. A beam on
two supports and one fixed at one end came out the same as the textbook formulas, and 22 frames
agreed with a second program written to check them. Typing the numbers is slow, and working out the
sections takes longer than the rest. It has no dimensions or drawing tools.
