# Backlog / Living Calendar

Cross-project running list — the "what should I focus on this week?" reference.
Unlike `calendario_huerta.md` (vegetable-bed specific), this covers the whole
property: fruit trees, backlog projects, anything not tied to one patch file.
Pull from this on any conversation; add to it as things come up.

---

## Garden to-dos (added 2026-11-11, see [vegetable_patches.md](vegetable_patches.md))

- [ ] Luffa: 2 pre-germinated seeds planted in the tunnel 2026-12-14; 2nd batch (older seeds) now germinating in a ziploc, check every 2-3 days and plant as roots reach 1-2 cm
- [ ] Check the big beet(s) — decide harvest before they go woody
- [ ] Corn + pumpkin re-sown 2026-11-11 in the empty row: label rows, don't weed inside until ~15 cm. Identify corn vs sunflower in the surviving row (~8 plants, 40 cm) and decide on beans for the three-sisters guild
- [x] Peas: seed plants harvested 2026-12-10 (pods were starting to split). Remaining: finish drying indoors 1-2 weeks, shell, freeze 48-72 h (weevil), store in sealed jar with desiccant, labelled (details in [vegetable_patches.md](vegetable_patches.md) notes)
- [ ] ~April 2027: germination test on saved pea seed (10 seeds, damp paper towel) before the May sowing
- [ ] Old raised bed: plan deep aeration (autumn/winter 2027) before next sowing
- [ ] ~Nov 18-21: check germination in the new 2×2 m bed, corn/pumpkin lines, amaranth/pumpkin patch, tunnel pumpkin (all sown 2026-11-11); label rows
- [ ] Chard seed: let bolsón 2 stalks dry fully, collect, store labelled
- [ ] No-till potato mulch: check for shoots in 2–3 weeks, top up hay
- [ ] Identify the Turkish beans' habit (bush vs trellis); if trellis, try moving them from the new 2×2 m bed to the mesh tunnel (next ~2 weeks, workload permitting)
- [ ] Berry fence (pea line): next visit, check the ~4 gifted raspberry transplants (15–20 cm when planted) — how many survive/where, and clear wild zarzamora away from them (see [vegetable_patches.md](vegetable_patches.md))
- [ ] Artichoke: ~7 more small heads to harvest as they fill
- [ ] Amaranth re-sow (optional, "maybe soon")
- [ ] Zucchini and 3-sisters pumpkin batch still unsown — good window now (warm soil)

## Current seasonal notes

### Winter (Jun-Aug) — dormant deciduous fruit tree watering

Durazno, ciruela, cerezo, pelón (and manzana/pera once they drop leaves) go
fully dormant and leafless in winter — **this is normal**, not a stress signal
(unlike palta, which is evergreen and shouldn't be dropping leaves).

- Dormancy = minimal water demand (no transpiration). **Overwatering risk
  (root rot in cold+wet soil) is higher than underwatering risk** during
  this window — err toward watering less, not more.
- Exception: a genuinely prolonged dry stretch (3-4+ weeks, negligible rain)
  can still stress roots, especially on younger trees.
- **Moisture check with mulch + manure layer at the dripline**: don't judge
  by the mulch or the manure layer itself — both hold moisture far longer
  than the mineral soil underneath and will read "damp" long after the
  actual root-zone soil has dried out. Pull mulch aside, dig past the
  manure layer into the mineral soil a few inches down, and judge from there.
- Winter is also a good window for structural pruning while trees are
  leafless/dormant.

### Oct 2026 — plant 2nd avocado batch (4 baby paltas) into ground

**Progress 2026-11-04:** 2 planted ~Oct 21, 3rd planted week of Nov 2. 4th still
to plant (confirm). Check shade cover on the new ones before the heat arrives.

4 younger avocados currently potted on the house porch, not yet in soil (see
[avocado.md](avocado.md) "Second batch" section, logged 2026-08-31). Recommended
sequence:
1. **Now → Sept**: harden off gradually (more outdoor/sun exposure) while still
   potted; build each tree's shade-cloth structure ahead of transplant.
2. **October 2026**: target planting window — after frost risk clears but
   before summer heat, avoiding the Jan/Feb timing that likely stressed the
   first batch.
3. **At planting**: confirm drainage (no pooling) before committing, given the
   first batch's overwatering/root-rot scare.
4. **~May 2027**: build anti-frost tents (frost cloth + thermal-battery
   buckets) ahead of these trees' first winter in the ground.
- Hold off any liquid feed (banana tea, compost leachate, etc.) on this batch
  until each tree is confirmed stable post-transplant.

### Late Aug / spring — orange tree micronutrient correction

Both mature naranja trees have trended toward smaller/more acidic/less sweet
fruit over the years (see [fruit_trees.md](fruit_trees.md), noted 2026-07-27).
Working hypothesis: never-fertilized trees + high soil pH (~pH 8, see
[[soil_ph]]) causing Fe/Zn/Mn lockout.

- **Late Aug (pre bud-break):** soil-side correction — chelated Fe/Zn/Mn
  granules or elemental sulfur at the dripline.
- **Sep-Oct (spring flush, post-bloom):** foliar chelated micronutrient spray
  on new leaves.
- **Dec-Jan (fruit sizing):** second foliar round — this is the window that
  most directly affects sweetness of the fruit that hangs through next winter.
- Also: watch spring leaves for asymmetric blotchy mottling (would point to
  citrus greening/HLB instead of a nutrient issue — reassess if seen).

---

## Active workstreams (multi-session initiatives)

Initiatives in flight across sessions. Surface these proactively when relevant; check pending-questions files when resuming.

### LoRa IoT initiative (started 2026-05-30)
User owns 2 × Heltec Wireless Stick boards (915 MHz). Two deployment specs drafted (pure sensing), currently blocked on baseline answers. The former third spec (soil-moisture irrigation) moved out — see Irrigation control below.
- Pending answers: [lora_pending_questions.md](lora_pending_questions.md)
- Project specs: [frost_alarm.md](frost_alarm.md), [well_monitor.md](well_monitor.md)

### Irrigation control (merged 2026-07-27)
Full detail (incl. the weather-data watering advisory idea, now Layer 3) lives in the spec. Merges what were three separate threads — the WiFi tap/valve control prototype, the LoRa soil-moisture-triggered irrigation project, and the weather-data watering advisory backlog idea — into one staged project: actuation (phone→valve) → local automation (soil moisture) → weather-driven decision layer. Reuses one of the already-owned Heltec boards; only needs the LoRa gateway if a zone ends up outside WiFi range.
- Spec: [irrigation_control.md](irrigation_control.md)
- Pending: tap type (quarter-turn vs multi-turn), which tap/zone, power/WiFi at that spot (see validation questions in the spec)

### Tropical greenhouse (started 2026-07-26)
Walk-in greenhouse (~6×8m, ~4m tall) to let mango/pineapple/tropical species survive winter, built around the existing avocado frost-tent site. Two structural options in parallel: wood+film MVP first, metal+polycarbonate as target end-state. Hard requirements: manual venting (overheating risk) and using the on-site power outlet for heating/fans.
- Spec: [greenhouse.md](greenhouse.md)
- Pending: actual footprint measurement, bay spacing for the metal-frame option, mockup image prompt (once wall/vent layout is settled)

### Mesh arch tunnels (started 2026-07-26)
A handful of steel-mesh walk-through arches (vertical trellis, priority crops: zapallo + luffa, tomato deprioritized here since it's grown elsewhere). N-S orientation currently favored — gives both faces a usable half-day of direct sun, vs. E-W's one-excellent/one-poor split, which matters since neither priority crop wants a shade side. Wind loading (pampero/sudestada) and airflow-through-tunnel (mildew risk) are secondary factors.
- Spec: [mesh_tunnels.md](mesh_tunnels.md)
- Pending: actual mesh sheet dimensions, final arch shape (tall/narrow vs wide/shallow — blocked on building one alone), number/location of tunnels, anchoring method, zapallo variety (fruit-weight/sling question)

---

## Open backlog items (small projects to scope)

### Vino de mora (2026-11-07) — season is NOW
Mulberry (black-ripening + white) in season Oct–Dec. Guide in [vino_de_mora.md](vino_de_mora.md).
- [x] Batch 1 started 2026-12-14: 2.3 kg mora, 800 g sugar, 1 lemon, 5 g wine yeast, primary in wide container covered with cloth
- [x] Kit decided: simple version, 5 L damajuana with airlock plug + 5 g wine yeast sachet (confirmed wine yeast, 2026-12-14), no densímetro
- [ ] **Overdue, do now** (checked 12/27: no mold, no off smell, no vinegar taste): strain without squeezing hard, fill the 5 L damajuana to the neck with airlock; top up with boiled-cooled water if short
- [x] Primary container: user has a larger wide-mouth container, covered with cloth, no airlock needed (2026-12-14)

### Chicken coop: built, wheels pending (updated 2026-12-09)
Structure is built (small deviations from v6). Remaining: the wheel mechanism.
- [ ] Send more photos of the built coop (other angles) to correct model v7
- [ ] Decide wheel position: inside the frame (back window blocks outside wheels); then buy wheels (check under-floor clearance, ~26 cm wheels)
- [ ] (old, pending that decision) Buy 2 pneumatic wheels (3.50-8, rated >= 150 kg each, 16 mm hub) before the herrero or any post drilling; spec, vendor questions and install tips in the *Ruedas* section of [chicken_coop.md](chicken_coop/chicken_coop.md)
- [ ] Measure the loaded wheel radius, set the shaft height from it, drill and sleeve the shaft holes
- [ ] Herrero: shaft, cranks (same angle), stub axles; prototype one wheel first
- [ ] First lift test with the coop empty

(older design-phase notes below are historical)
### Chicken coop, design phase (2026-09-11, updated 2026-09-29)
Mobile tractor, 5 hens to start, ~2×4 m, eggs only. Design v0 and material
list in [chicken_coop.md](chicken_coop/chicken_coop.md). Predator pressure is low but not
zero: moderate spec (welded mesh, nightly pop-hole lockup, small skirt).
Next: measure the reused window, decide human access (end door vs. lift-up
roof), choose placement, then a Mercado Libre price pass before buying.

### Buy pest traps — durazno/membrillo (2026-08-19)
Neither owned yet. Both needed before committing to any recurring
preventive spray (jabón potásico + neem) on durazno through bloom — see
[fruit_trees.md](fruit_trees.md) for full reasoning.
- **Grafolita pheromone trap** — durazno (amber gum at shoot tips last
  season, leading suspect).
- **Fruit-fly trap** (yellow sticky + attractant, or DIY vinegar trap) —
  durazno (co-suspect) and membrillo (rotten/malformed fruit last season,
  no shoot-tip gum, so grafolita less likely there — see fruit_trees.md).

### Greenhouse schematic → 3D visualization (2026-08-02)
Decided against AI-image-gen mockups in favor of an actual CAD-based
approach, staged:
1. **Build an OpenSCAD parametric script** encoding the current spec (6m ×
   9m × 4m, N-S orientation, bay spacing) as the source of truth for the
   structure.
2. **Manually review the rendered PNGs** to sanity-check the schematic
   visually — e.g. confirm the diagonal bracing/knee braces at each post
   (see Option A weak points in [greenhouse.md](greenhouse.md)) look right
   before committing to a footing layout.
3. **Eventually build a three.js web viewer** (interactive, no install) for
   a more shareable/presentable visualization once the schematic is settled.
Full path comparison and rationale in [greenhouse.md](greenhouse.md).

---

### Limón — pulgones (aphids) on new shoots (2026-10-08)
Black aphids on a tender shoot tip with curled leaves, near flower buds. Details and reasoning in [fruit_trees.md](fruit_trees.md).
- [ ] This week: prune/bag the worst curled tip, hand-wipe the rest, water-jet shoots every 2-3 days
- [ ] Check trunk for ants; add sticky barrier if present
- [ ] Re-check in ~1 week (also naranja/mandarina/quinotos); if spreading → jabón potásico at dusk, not on open flowers
- [ ] No nitrogen/manure/seaweed on the lemon this spring
- 2026-11-04: outbreak spread to many branches → applied jabón potásico + neem on lemon (+ mandarina preventive, durazno/ciruelo leftovers). 
- [x] 2026-11-15: 2nd round of neem applied on lemon
- [ ] ~Nov 18-20: re-check lemon colonies (3rd round only if still alive); check ants on trunk
- [ ] Durazno: cut open a few aborted/shriveled fruitlets (larva = grafolita, rot = monilia, clean = normal drop); clear fallen fruit. Reminder: pest traps still unbought (see above)
- [x] Pelón (2026-12-03): cut open, brown pulp + small worm, flies + puncture marks on nearly all fruit = likely mosca de la fruta. Pelón crop lost
- [ ] Pick ALL pelón fruit (tree + ground), seal in bag in the sun ~1 week or freeze, discard (not compost)
- [ ] Hang fruit-fly traps THIS WEEK (durazno and ciruelo ripening next); pick ripe fruit promptly, clear drops weekly
- [ ] Next season: bag fruit at walnut size (pelón, durazno, ciruelo); consider spinosad bait
- [ ] Aug-Sep 2027: hang fruit-fly + grafolita traps before fruit set; plan bait sprays (spinosad, Bt) from first catches. See fruit_trees.md "2027 preventive plan"

### Ciruelo — air layer on broken branch (2026-11-17)
Branch broke under fruit load; air-layer wrap set (bottle + soil + black nylon). Details in [fruit_trees.md](fruit_trees.md).
- [ ] Keep wrap moist; thin ciruelo fruit and prop arching branches
- [ ] ~early Jan 2027: check for roots; cut below and pot if rooted

### Mulch ring + flower removal — young apple (2026-10-08)
Red Delicious (planted 2026-08): pinch off the pink-bud flower clusters now (keep leaves), and clear turf in a ~1 m ring around the trunk and mulch it (wood chips or straw, kept off the trunk). Cherry: same ring if it lacks one. Reasoning in [fruit_trees.md](fruit_trees.md).
- Later (July, dormancy): pick a central leader on the apple.

## How to use this file
When asked "what should I focus on this week / this month?", check this
file's current seasonal notes plus `calendario_huerta.md`'s month-by-month
section, and the pending-questions files for any active LoRa workstream.
