# Redrawing the world map
1. Copy this folder to a work folder on a normal disk. `pip install numba scipy pillow numpy`
2. `python3 land_map.py` paints the land, coast, cliffs, caverns and roads (about 10 seconds).
3. `python3 place.py` puts the towns, trees, rocks, minibosses and bosses on it (about 3 seconds).
4. `python3 label.py` adds pins, names and the key, and writes to /tmp/wm. `python3 label.py --save` writes to the project folder. Give numbers to draw only some pages, 0 is the world map and 1 to 6 are the areas.
Buildings are small 3D models in build.py, build2.py and build3.py: `python3 mk.py <name>` redraws one into out/.
Quest pins, names and short lines are the lists Q, N, G and L at the top of label.py. Positions are in map pixels (2400 by 1560).

## Lairs and dungeons
- build4.py holds the six boss lairs (a back half and a front half, so the boss stands inside): `python3 build4.py` redraws them.
- build5.py holds the dungeon props: `python3 build5.py <name>`.
- foes.py and foes2.py draw the 30 enemies at map size.
- `python3 dungeon.py` draws the six dungeon maps into out/dungeon1.png to 6 (about 6 seconds). Rooms and paths are in D, what stands in each room is in d1 to d6.
- Room names and lines are in DUN in label.py. `python3 label.py 11` to `16` draws one dungeon page.
