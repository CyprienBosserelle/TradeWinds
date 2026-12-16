# Trade Winds

A top-down sailing and trading game that runs in the browser. You captain a small merchant ship across a world of island and shallow seas. The wind decides where you can go and how fast you get there. Explore uncharted waters, trade between five seafaring cultures, carry passengers and contracts, and keep your crew fed while you weather storms, reefs and pirates.

The whole game is a single self-contained HTML file with no build step and no dependencies.

## Playing

Open `trade-winds.html` in a modern desktop or mobile browser. The game needs **WebGL2** to draw the sea. Current versions of Chrome, Edge, Firefox and Safari all support it.

On the start screen, choose:

- **Home culture:** Norse, European, Chinese, Arab or Polynesian. This sets your starting harbour, your first ship and the merchants who trust you from day one.
- **Map size:** Standard (16 harbours), Large (30) or Huge (42). The Huge map is split into two hemispheres, with cold seas at the top and bottom and the tropics in the middle.

Every new voyage generates a new map.

### Controls

| Action | Mouse / touch | Keyboard |
|---|---|---|
| Set a course (the autopilot tacks upwind for you) | Click or tap the sea | |
| Sail into a harbour and dock | Click the harbour | `E` when close |
| Steer by hand | ◀ ▶ buttons | `←` `→` or `A` `D` |
| Hoist or reef sails | Hoist / Reef buttons | `↑` `↓` or `W` `S` |
| Zoom | + / − buttons, scroll wheel | `+` `−` |
| Time speed (1×, 2×, 4×, 8×, 16×) | Speed buttons | `1` to `5` |

## Features

### Wind and weather
- **Real wind belts by latitude:** light, fickle winds in the equatorial doldrums; steady easterly trade winds in the subtropics, angled slightly toward the equator; calm horse latitudes; and strong westerlies at high latitudes. Wind speed and direction drift a little over time.
- **Points of sail matter:** every ship has a no-go zone into the wind and a speed curve for each angle. Sailing upwind means tacking.
- **Storms that damage your ship:** tropical cyclones in the tropics, with a calm eye, and snowstorms at high latitudes that also cut visibility. Reefing your sails reduces the damage.

### Exploration
- **Fog of war:** the sea starts grey and is charted as you sail.
- **Hazards:** reefs, shoals, rocks and sea ice.
- **Landmarks** to discover. Cartographers buy and sell charts of them.
- **The chart table:** at any cartographer, open a full chart of everything you have explored. Read harbour names, measure distances in leagues, drop your own markers and set sail for them. Markers appear on the sea, and arrows at the edge of the screen point to them while you sail.

### Five cultures
Each culture has its own harbour names, town architecture, inns, passengers, specialty goods and shipyard.

| Culture | Region | Specialties | Ships built |
|---|---|---|---|
| Norse | Cold seas | Furs, amber, whale oil | Knarr, whaler |
| European | Western temperate seas | Cloth, wine | Sloop, cutter, schooner, brigantine, clipper, East Indiaman |
| Chinese | Eastern temperate seas | Tea, silk, porcelain | Junk, lorcha |
| Arab | Western tropical coasts | Spices, coffee, incense, sugar | Dhow, baghlah |
| Polynesian | Eastern tropical islands | Pearls, copra, rum | Double canoe, flying proa |

### Trade
- **Staples:** grain, timber and tools are bought and sold in every harbour, at slim margins.
- **Port sizes shape the market:**
  - *Small harbours* sell their specialties but buy only staples.
  - *Market towns* also buy a few wanted foreign goods at a premium.
  - *Great ports* buy goods of every kind and resell some imports.
- **Diplomacy:** foreign harbours sell you only staples until you open relations. Carry an envoy on a **diplomatic mission** to unlock their specialties. Follow up with a **trade mission**, a delegation plus gifts from your homeland, to unlock their full range and get their smaller harbours to buy any goods.
- Prices move with supply: buying raises a port's price, and selling lowers it.

### Contracts from the pub
- **Passengers** and **freight**, with deadlines.
- **Surveys** of uncharted waters and **expeditions** to find landmarks.
- **Diplomatic** and **trade missions**.
- **Science contracts** (great ports only): tag whales, turtles, manta rays, sharks, seals or orcas for naturalists, or take water samples at marked stations for oceanographers. Both need cabins and hold space for people and equipment, and pay only when you return to the harbour that hired you.

### Ships and upgrades
Twelve hulls, each with its own speed, pointing ability, hold, cabins, crew and traits. For example:
- The **double canoe** and **proa** skim over shoals and reefs. The proa *shunts* instead of tacking.
- The **dhow** and **baghlah** gain speed in the trade winds.
- The **junk** has watertight bulkheads that cut damage by a third.
- The **knarr** can row through calms.
- The **whaler** is ice-strengthened.
- The **clipper** is the fastest large ship but fragile in storms.
- The armed **East Indiaman** earns premium freight rates.

Shipyard upgrades include extra hold space, extra cabins, fine canvas sails, copper sheathing, a reinforced hull, a crow's nest and spyglass, a rainwater catcher, fishing gear, swivel guns and hidden compartments.

### Life at sea
- **Provisions and water** are consumed daily by crew and passengers. With fishing gear, sailing through a school of fish restocks your provisions.
- **Pirates** chase ships whose holds are at least half full of trade goods and that carry at least 250 gold. They take some cargo and gold, never food or water, and they never hurt the crew, though boarding damages the hull. Outsail them, run for a harbour, or fit guns and hidden compartments.
- **Wildlife** varies by climate:
  - Dolphins, which are rare, escort you and point to a good harbour. Whales are a hazard to steer around.
  - Manta rays, sea turtles, and schools of sardines, salmon and tuna.
  - Sharks that scatter the fish.
  - Penguins, seals and orcas in the cold seas.
  - Gulls that commute between the nearest harbour and your ship.
- **Day and night** cycle, which you can turn off on the start screen.

### Saving
Use **Save** for three manual slots plus an autosave. Saves are stored in the browser's `localStorage` when the file is opened directly. You can also export a save as a file or a copyable code and import it on another device.

## Technical notes
- **Rendering:**
  - A full-screen WebGL2 fragment shader draws the ocean, coastlines, surf, reefs and shoals from a baked signed-distance-field texture of the world.
  - A Canvas 2D layer on top draws ships, towns, wildlife, storms and the interface.
- **World generation:** seeded and deterministic. A save stores only the seed and what has changed, and the map is rebuilt on load.
- **Routing:** the autopilot plans routes around known hazards with A\* and string-pulling, then tacks automatically when the course is upwind.
- **Single file:** all code, styles and assets are in one HTML file of about 220 KB. Every graphic is drawn in code; there are no image assets.


## Authors
Cyprien Bosserelle (core design and ideas), 
Violette Bosserelle (concept), 
Eliot Bosserelle (concept), 

The code for Tradewinds was created with the help of coding AI.
