# **O.N.E. Living Commons Game — Synoptic Architecture & Systems Compendium (`_synoptic.md`)**

**Document Version:** 1.0.0  
**Repository Path:** `game/`  
**Persona & Author:** Kyberlex (`kyberlex@proton.me`)  
**License:** AGPL-3.0-or-later  
**Status:** Canonical System Reference & Synoptic Blueprint  
**Updated:** 2026-10-05  

---

## **1. EXECUTIVE SUMMARY & CIVILIZATIONAL VISION**

The **Open Networked Earth (O.N.E.) Living Commons Game** (`game/`) is a client-side, local-first Solarpunk city-building and thermodynamic resilience simulation. 

Unlike conventional resource-management games that simulate extractive capitalist economies (fiat money accumulation, speculative real estate, infinite growth, environmental destruction), the O.N.E. game simulates the **physical transition to a moneyless, post-scarcity, thermodynamically balanced civilization** anchored in the Living Constitution of Open Networked Earth:
* **Strict Thermodynamic Physics:** All flows obey physical conservation laws (First and Second Laws of Thermodynamics, Leontief input-output balances). Energy and water cannot appear from thin air; every machine suffers entropy and wear.
* **Dynamic Usufruct ("Use It or Lose It"):** Dwellings and workshops belong to the community commons. Citizens possess secure occupancy while active, with zero private land ownership or landlord extraction.
* **Cooperative PvE Mechanics:** There is zero player-versus-player griefing. The adversary is exclusively systemic entropy, climate volatility, and the legacy financial extraction system.
* **Dual-Track Handshake:** In-game modules directly mirror real-world open-hardware blueprints (3D printable .STL CAD files and Home Assistant YAML packages).

---

## **2. SYSTEM ARCHITECTURE & REACTIVE DATA FLOW**

```mermaid
graph TD
    subgraph UI_Layer["User Interface & Interaction Layer"]
        HUD["GameHUD (hud.js)"]
        Dock["Contextual Bottom Dock"]
        ObjCard["Primary Objective Card"]
        Modals["Modals Layer (Inspector, Dispatch, Chores, Map, Events)"]
        Embark["EmbarkationDesk (embarkation.js)"]
    end

    subgraph Simulation_Core["Thermodynamic Simulation Core"]
        State["GameState (state.js)"]
        Physics["Conserved Thermodynamic Balances (⚡, 💧, 🥗, 👥)"]
        Loop["Day/Night Tick & Weather Engine"]
        ChorePool["Labor Pool & Automation Trajectory"]
    end

    subgraph Visual_Audio["Living Canvas & Audio Synthesizer"]
        Canvas["SettlementCanvas (settlement_canvas.js)"]
        Circadian["Circadian Lighting Overlay (Dawn/Noon/Dusk/Night)"]
        WeatherFX["Dynamic Rain, Wind & Particles"]
        Sprites["Pioneers, Van, Modules & Convoys"]
        Audio["SoundFX Web Audio Synthesizer (sound_fx.js)"]
    end

    subgraph Cartography["Planetary Cartography Engine"]
        Leaflet["WorldMapController (world_map.js)"]
        Terminator["Solar Terminator (solar_terminator.js)"]
        Mesh["Reticulum Regional Mesh & Sister Nodes"]
    end

    Embark -->|Initializes Node| State
    State -->|Emits State Changes| HUD
    State -->|Feeds Entity Data| Canvas
    Canvas -->|User Click / Hover| State
    Canvas -->|Tactile Juice Events| Audio
    HUD -->|Triggers Actions| State
    HUD -->|Opens Modals| Modals
    Modals -->|Mutates State| State
    State -->|Daily Rest Loop| Loop
    Loop -->|Updates Weather & Yields| Physics
    Physics -->|Adjusts Chore Needs| ChorePool
    State -->|Supplies Convoys & Nodes| Cartography
```

---

## **3. THE 5 NON-NEGOTIABLE GAME DESIGN FILTERS**

To avoid legacy simulator UX friction, every system in `game/` is strictly governed by 5 design filters:

| Filter | Core Principle | Implementation in `game/` |
| :--- | :--- | :--- |
| **1. Ultra-Simple Copy** | `[Problem in 5 words] + [Action] + [Benefit]` | Tooltips and alerts are 1–2 short sentences; zero academic filler. |
| **2. Instant Sensory Juice** | Every player action causes an immediate visual reaction | Spring bounces on placement, dust puff particles, floating `+15 kWh` deltas, Web Audio clicks. |
| **3. Contextual Bottom Dock** | Maximum 3–4 buttons visible at once | Dynamic dock changes based on the active milestone (e.g. Solar, Cistern, Garden, Rest). |
| **4. Always-On Objective Card** | Clear immediate goal pinned at top-left | Displays current task, live progress bar (`120 / 500 L`), and milestone reward preview. |
| **5. Strict Progressive Disclosure** | "The Gated Horizon" | Days 1–6: Local campsite only. Day 7: Radio antenna unlocks Regional Map. Day 15: FabLab unlocks 3D CAD. |

---

## **4. CORE SIMULATION SUBSYSTEMS**

### **4.1. The Four Conserved Physical Balances**
1. **⚡ Energy (kWh):** Generated via bifacial solar arrays (sun-tracking) and wind turbines (Betz limit). Stored in van AGM batteries and stationary LFP banks. Consumed by water pumps, FabLab tooling, heating, and vehicle recharging.
2. **💧 Water (Liters):** Harvested via rainwater swales, cisterns, and morning dew catchers. Consumed for pioneer hydration (3 L/person/day) and greenhouse irrigation. Greywater reed-beds biologically recycle 65% of outflow.
3. **🥗 Food (Kilocalories):** 2,200 kcal/day nutritional baseline per pioneer, except in a certified shortage shared by all. Provided initially by van dry storage rations, transitioning to bio-intensive greenhouses, aquaponic flumes, and agroforestry food forests.
4. **👥 Labor & The 6-Hour Chore Pool:** 3 pioneers provide 6 hours of daily collective labor (2 hours/day per adult). Unautomated tasks (water hauling, weeding, panel dusting) drain this pool. Building open-hardware automation permanently extinguishes manual chores, unlocking free creative time.

### **4.2. Spatial Master Grid & District Zoning**
The settlement expands radially across 5 distinct bioclimatic functional districts:
* **District 1: Pioneer Commons (`radius: 120px`):** Camper van campsite, communal fire hearth, and the future Central Agora gathering circle. Heavy machinery is discouraged.
* **District 2: Agro Belt (`radius: 260px`, South/East):** Bio-intensive greenhouses, permaculture swales, and food forests positioned for optimal sunlight.
* **District 3: FabLab & Machine District (`radius: 420px`, West):** CNC gantry mills, 3D printers, woodworking shop, and electronics bench situated downwind.
* **District 4: Residential Ecovillage (`radius: 600px`, East/North):** Modular Habitat Units (MHUs) arranged around quiet pedestrian courtyards.
* **District 5: Transit & Vertiport Hub (`radius: 800px`, Far West):** Cargo trike depot and autonomous drone landing pads connecting to regional trails.

### **4.3. Regional Logistics & Reticulum Mesh**
* **Electric Cargo Trikes:** 250 kg freight capacity, 60 km overland range, 1.5 kWh/100 km draw. Connects proximate nodes along bike greenways.
* **Autonomous VTOL Cargo Drones:** 25 kg high-speed precision payload, 45 km radius, 0.8 kWh per sortie. Traverses rugged mountain topography.
* **Federated Trade:** Non-monetary mutual-aid exchange between sister nodes (e.g. trading Val di Susa precision electronics for Val di Cecina geothermal grains).

### **4.4. Four-Season Dynamic Climate & Crisis Resilience**
* **Astronomical Solar Curves:** Real seasonal sun angles and daytime length calculated dynamically based on node latitude.
* **Extreme Weather Contingency Protocols:**
  - Stage 1: Water conservation shutdown.
  - Stage 2: Unsealing the 300L camper van emergency bladder.
  - Stage 3: Atmospheric water generation chiller in FabLab.
  - Stage 4: Deep aquifer solar pumping.
  - Stage 5: Mesh emergency mutual-aid water convoy.
  - Stage 6: The Legacy Water Truck dilemma deliberated in Agora Demarchy Assembly.

---

## **5. CURRENT CODEBASE STATUS & ROADMAP GAPS**

The foundational engine (`main.js`, `state.js`, `settlement_canvas.js`, `hud.js`, `sound_fx.js`, `world_map.js`) is robust, fully operational, and compiles with zero errors on Vite (`http://localhost:5174/`).

**Active Progress Highlights:**
* **Completed (Epic 1.1 — Reconnaissance Tour & Automatic Siting):**
  - The 3-Stop Civilizational Preview Tour in `embarkation.js` and `world_map.js` seamlessly guides new players across Yukon Haven (Stage 1 Seed Camp, $50k debt), Monte Sole (Stage 2 Ecovillage, $15k debt), and Detroit Delray (Stage 3 Sovereign Superblock, $0 debt) with interactive synoptic module inspection tooltips explaining thermodynamic yields.
  - Automatic Local Geolocation seamlessly centers the map on the player's real-world browser watershed, calculates localized solar irradiance (kWh/m²/yr) and precipitation (mm/yr), renders top 3 regional urban hubs, offers 6 established Candidate Corridors (Alps, Andes, Galicia, Sahel, Amazon, Kerala), and provides a silent privacy-first Mediterranean fallback without alert dialogs.
* **Completed (Epic 1.2A — Dynamic Zoning Guidelines & Commons Sanctuary):**
  - Subtle, non-intrusive architectural guidelines in `settlement_canvas.js` (`renderZoningGuidelines`) rendered during ghost building placement: Amber Solar & Microgrid Sector (South) with unshaded irradiance vectors, Cyan Hydrological Spine (North / Slope) with gravity drainage contours, Steel Machine Shop & Logistics Axis (West) connecting to freight corridors, Emerald Residential Pod Courtyards (East) for future MHUs, and Commons Sanctuary (64m) protecting the village hearth and central agora.
* **Completed (Epic 1.2B — Soft Thermodynamic Proximity Feedback):**
  - Instant sensory feedback pill badges rendered in real time below ghost building previews during placement: unobstructed solar irradiance (+15 kWh/d) vs canopy shading (-30%), natural slope gravity flow (0 kW) vs uphill pumping load (+0.5 kW/d), and quiet courtyard (+10 morale) vs workshop acoustic vibration (-15 morale).
  - Wired to physical simulation math in `state.js` (`restUntilTomorrow`), permanently attributing thermodynamic modifiers to placed infrastructure.
* **Completed (Epic 1.3 — Organic Clearing Expansion & Dynamic Carrying Capacity):**
  - Organic scaling of village clearing radius across civilizational milestones: Stage 1 (340px Seed Campsite), Stage 2 (520px Ecovillage), and Stage 3 (750px–900px Full Dunbar Cell with 3 residential pods).
  - Procedural vegetation system in `settlement_canvas.js` maintaining 6 central campsite landmark trees while dynamically regenerating the perimeter forest beyond the active clearing boundary (`rebuildTrees`).
  - Solarpunk carrying capacity soil apron and bio-perimeter dashed telemetry contour rendered on ground canvas (`renderGround`).
  - Smooth zoom-to-cursor wheel navigation with fluid limits from 0.30x macro-district overview to 2.4x pioneer inspection.
* **Completed (Epic 1.4 — The Camper Van Transition & The Central Agora):**
  - Modular Habitat Unit (`mhu_dwelling`) CLT bio-dwelling (shelter capacity: 3 pioneers, living sedum roof with blossoms) added to construction catalogue and dock tiers.
  - Automatic milestone trigger upon completing the 3rd MHU (`state.js:retireCamperVanToLogistics()`):
    * Repositions pioneer camper van to the Western Logistics Slipway at `(-170, 20)` with status `auxiliary_standby`.
    * Consecrates coordinate `(0, 0)` as the permanent Central Agora & Pioneer Fire Hearth, rendered with concentric flagstone pavers, curved timber benches, and sunken stone hearth with animated radial heat glow, flickering flame tongues, and floating ember particles.
    * Unseals camper van auxiliary reserves: +300 L potable water capacity & stored water, +15,000 kcal emergency dry rations cache, and +20 community morale surge.
    * Celebratory Solarpunk milestone modal (`event_modal.js:renderMilestoneModal`) with acoustic guitar strum soundscape and dedicated Agora/MHU panels in `building_inspector.js`.
* **Completed (Epic 1.5 — The 50-MHU Dunbar Horizon & Adjacent Node Mitosis):**
  - Dunbar carrying capacity tracking in `state.js` (`getDunbarProgress()`) scaling to the 50-MHU / 150-resident equilibrium threshold.
  - "Cellular Mitosis" Founding Expedition (`state.js:launchCellularMitosis()`):
    * Founds **Node 02 (Sister Node)** in adjacent hex cell (12 km away) settling 3 seasoned pioneers with the expedition camper van.
    * Activates 3 inter-node lifelines: 12 km overland bike greenway (rapid cargo shuttle corridor), high-voltage DC (HVDC) microgrid bus (+20 kWh energy balancing buffer), and line-of-sight Reticulum mesh link (zero-latency telemetry).
    * Restores pioneer morale to 100% and triggers celebratory milestone modal.
  - Interactive Cellular Mitosis Hub card in `world_map_modal.js` displaying carrying capacity telemetry, mitosis dispatch button, and dedicated Sister Node 02 greenway card with rapid shuttle actions.
  - Central Agora inspector integration in `building_inspector.js` providing direct access to the Cellular Mitosis hub.

* **Completed (Epic 2.1 — Fleet Architecture & Vehicle Types):**
  - Canonical zero-emission logistics fleet specifications exported via `VEHICLE_SPECS` in `state.js`:
    * **Electric Cargo Trikes (Overland Fleet):** 250 kg freight box, 60 km range, 1.5 kWh/100 km energy efficiency, swappable 48V LFP battery packs, overland greenway and bike/cart corridor routing.
    * **Autonomous VTOL Cargo Drones (Aerial Fleet):** 25 kg precision freight payload, 45 km direct LOS flight radius, 0.8 kWh per sortie, high-C flight battery packs, aerial mesh corridors over ridges and valleys.
  - Fleet state management in `state.js`: `this.data.fleet` collection with `getVehicleSpecs()`, `getFleet()`, `commissionVehicle()`, `chargeVehicle()`, `serviceVehicle()`, and `rechargeFleet()`.
  - Automatic commissioning: building `Electric Cargo Trike Depot` auto-commissions `Solar Cargo Trike Alpha`; building `Autonomous Courier Vertiport` auto-commissions `SkyLink VTOL Courier Alpha`.
  - Rich interactive inspection suites in `building_inspector.js`: real-time fleet readiness, freight payload capacity, 48V LFP SOC%, range telemetry, solar microgrid top-off recharging, and vehicle assembly/commissioning actions.

* **Completed (Epic 2.2 — Regional Partner Nodes & Bioregional Specializations):**
  - Canonical partner node specifications registered and exported via `REGIONAL_PARTNER_NODES` in `state.js`:
    * **Val di Cecina (Geothermal & Agritech):** Exports geothermal steam-dried ancient grains (+12,000 kcal), natural borate mineral flux (+25% foundry speed), heavy copper busbars (+15 kWh microgrid capacity); demands microcontrollers, CNC milled brackets, medicinal herbs.
    * **Campi Flegrei (Volcanic Silica & Glassworks):** Exports Roman pozzolana cement binder (+5,000 L cistern waterproofing), refractory borosilicate vacuum tubes (zero winter solar loss), volcanic zeolite filter media (+20% greywater purification); demands fresh calories, preserved vegetables, battery storage racks.
    * **Alburni (Karst Hydrology & Timber Commons):** Exports structural chestnut beams (-1.0h MHU framing labor), karst spring water bladders (+2,500 L potable water), centuries-old olive oil (+5,000 kcal); demands solar inverters, water pump solenoids, educational mesh tablets.
    * **Barbagia (Highland Agroforestry & Wool Composites):** Exports compressed bio-insulation wool mats (+15% habitat thermal retention), aged mountain goat cheese (+6,000 kcal), heirloom legume seeds (+20% permaculture yield); demands 3D printing filament, bio-sensors, water purification membranes.
  - State management methods: `getSisterNodes()`, `getPartnerNode(nodeId)`, and `getRegionalNodePortfolio(nodeId)` providing standardized access for convoy manifest validation.
  - Interactive Reticulum cartography in `world_map_modal.js`: dedicated regional node cards with distinct icons (`🌋`, `🌲`, `🐑`, `♨️`), distance, signal, affinity, styled green/amber badges for exports & demands, and customized trade import catalogues.

* **Completed (Epic 2.3 — Logistics Engine & Convoy State Model):**
  - Canonical `convoys: []` state schema in `state.js` tracking route lifecycle: `id`, `type` (`cargo_trike` or `vtol_drone`), `origin`, `destination`, departure/ETA timestamps, `status` (`in_transit`, `weather_delayed`, `arrived`), `cargoManifest`, `returnManifest`, assigned `pioneerDriverId`, docked/active `vehicleId`, distance, and dynamic `transitEvent`.
  - Comprehensive trade dispatch workflow (`dispatchConvoy()`):
    * Fleet vehicle availability validation, 48V LFP battery / high-C drone energy draw calculations, and payload weight limit verification (250 kg freight box / 25 kg aerial pod).
    * Outbound resource deductions from local stores, companion driver reservation, and vehicle status transition to `in_transit`.
    * Bioregional exchange engine (`generateReturnManifestForNode()`) generating reciprocal imports: Cecina ancient spelt grains, Campi Flegrei pozzolana binder, Alburni chestnut beams & karst water, Barbagia mountain wool & aged cheese, or precision tooling schematics.
  - Daily simulation integration (`updateConvoys()` inside `restUntilTomorrow()`):
    * Dynamic transit events: `weather_delayed` automated shelter delays during high ridge winds (>40 km/h) or heavy rainfall (>25 mm), `trail_obstacle` keyline swale bypasses, and `mutual_aid_encounter` shared permaculture forage (+500 kcal, +5 Morale).
    * Automated cargo unloader: replenishes kcal, water, and kWh upon arrival, unlocks imported schematics, updates node trade history/affinity, increments vehicle odometers and sortie counts, and docks vehicles back into settlement fleet.

* **Completed (Epic 2.4 — Logistics Desk Modal, Animated Corridors & Mesh Radar):**
  - **Transit & Vertiport Logistics Desk Modal (`logistics_modal.js`):**
    * Accessible globally via keyboard shortcut `L`, directly from Trike Depot & Drone Vertiport building inspectors, or from the Reticulum mesh console.
    * Features 3 dedicated operational panels:
      1. *Manifest Builder:* Dynamic sliders for food kcal (0.5 kg/1,000 kcal), stored energy (7 kg/kWh LFP), water (1.0 kg/L), and CNC tooling (+5 kg) with live payload mass calculations against vehicle limits (250 kg trike / 25 kg drone), route energy budgets, and reciprocal inbound commodities previews.
      2. *Fleet Management:* Live fleet overview of docked and in-transit vehicles, battery SOC% gauges, mechanical wear health%, single-vehicle and fleet-wide microgrid top-off recharging, and open-hardware assembly bays for commissioning new trikes and drones.
      3. *In-Transit Telemetry & Radar:* Real-time status cards tracking active trade runs and dynamic transit events.
  - **Interactive Canvas Animations (`settlement_canvas.js`):**
    * Overland Solar Cargo Trikes departing from Trike Depot down the western logistics corridor with rotating spoked wheels, solar PV canopy glint, cargo tie-downs, and trailing procedural dust puff particles.
    * Autonomous SkyLink VTOL Courier Drones executing vertical pad liftoff, high-frequency spinning rotor blur, navigation strobes (port red, starboard green, tail white), pad downwash ground dust rings, and forward aerodynamic flight pitch accelerating northwest.
    * Inbound convoys docking and unloading crates with floating Solarpunk juice labels (`+15k kcal Ancient Spelt Grain!`) and fanfare audio upon arrival.
  - **Regional World Map & Reticulum Radar Integration (`world_map_modal.js` & `world_map.js`):**
    * Animated SVG vector radar view showing the central settlement node connected to 6 bioregional sister nodes via pulsing green dashed mesh link beams.
    * Real-time moving pulse dots traveling along Reticulum mesh paths displaying vehicle badges and ETA days remaining.
    * Seamless integration with Leaflet map overlays in `world_map.js`.

The remaining civilizational expansion tasks are catalogued in [`game/TODO.md`](TODO.md) across two macro pillars:
1. **Epic 3:** Four-Season Climate Engine, Evapotranspiration, and Extreme Weather Protocols.
2. **Epic 4:** Long-Horizon Progression, Civic Megaprojects, and Municipal Sortition Demarchy.


