# RIVER SURVEY PROCEDURE FOR OPENRIVERCAM DEPLOYMENTS — LOCAL BASE STATION WORKFLOW

> **Status (May 2026): RTK is parked at Sukabumi.** Two surveys at the
> Sukabumi site using this procedure produced ~99 cm horizontal /
> ~139 cm vertical check-point spread — ~30× the 3 cm gate. Root cause
> is not yet identified (urban RF, base coordinate quality, multipath,
> sky obstruction are all candidates). The Sukabumi re-survey is being
> arranged through IPB as a **total station** survey instead. This
> document is retained as the original RTK methodology for sites where
> conditions are more favourable, but is not the active path for
> Sukabumi 2026.
>
> See `Sukabumi_survey_salvage_methodology.md` for the salvage
> calibration the deployed Sukabumi station is currently running on,
> and `outsourced_survey_brief.md` for the vendor SOW being adapted
> for the IPB engagement.

**Equipment:** ArduSimple RTK base + rover + Android + GNSS Master + SW Maps
**Target Accuracy:** 1-2cm relative accuracy in the field; ~0.5-1m absolute during the survey, improved to 2-5cm absolute after PPP post-processing
**CRS:** UTM zone for your location (determine using instructions in Section 1)

> **Which document is this?** This is the local base station workflow — use it when cellular coverage is **not** available at your site, so network RTK (NTRIP) cannot deliver corrections in real time. You will deploy your own base station, log raw observations throughout the day, and determine absolute coordinates via PPP post-processing after the field day.
>
> **If cell coverage is available at your site,** use `SURVEY_PROCESS_v3_ntrip.md` instead — it's a simpler workflow that does not require a base station deployment, a survey-in, or PPP post-processing.
>
> **Important:** Do not run NTRIP on the rover at the same time as a local base station. The rover must have exactly one correction source. Receiving corrections from both a local base (via radio) and NTRIP (via cell) simultaneously will confuse the rover and produce unreliable positions. If you want to cross-validate the two methods, run them on separate sessions (see the cross-validation note in the NTRIP document).

## HOW THIS WORKS: UNDERSTANDING THE APPROACH

### Why We Need Survey-Grade Positioning

River flow measurements from video rely on a precise chain of data transformations. The camera captures moving water as pixels. Software converts those pixels into real-world velocities. Those velocities integrate across the channel to produce discharge estimates. Each step in this chain amplifies errors from the previous step. A 5cm error in ground control point position translates to velocity errors of 5-10 cm/s. Those velocity errors compound into discharge uncertainties of 10-20%.

Survey-grade positioning prevents this error cascade. When you measure ground control points with centimeter accuracy, you establish a foundation that maintains precision through the entire processing chain. The camera transformation becomes reliable. The velocity calculations stay within acceptable bounds. The discharge estimates support confident decision-making.

### The Base-Rover System

When cell coverage is unavailable at your survey site, a self-contained base-rover system provides centimeter-level relative accuracy without any network dependency. The base station sits at a known location, continuously receiving satellite signals and calculating what errors affect those signals. The rover moves to the points you want to measure. The base broadcasts corrections to the rover in real-time via radio. Common errors — atmospheric delays, satellite clock drift, orbital uncertainties — cancel out because both receivers experience nearly identical conditions.

This approach works because proximity matters. When base and rover sit within 10-20 kilometers of each other, they look through essentially the same atmosphere to the same satellites. The errors affecting one receiver also affect the other. Subtract the base's known errors from the rover's measurements, and you achieve 1-2 cm horizontal accuracy, 2-3 cm vertical.

With the base-rover system, RTK accuracy depends entirely on the base station's position accuracy. If your base coordinates are wrong by 30cm, your rover measurements will be wrong by 30cm. This is why base-rover surveys require Precise Point Positioning (PPP) post-processing — a global correction service that provides 2-5 cm absolute accuracy anywhere on Earth.

### Survey-In: Establishing Base Station Quality

Survey-in is a procedure the base station runs at the start of the field day to calculate its own position. The base collects position fixes continuously and averages them; individual fixes are noisy, but averaging over 30-60 minutes converges toward a stable position with ~0.25-0.5m absolute accuracy. That stability is good enough to support real-time RTK corrections for the rover during the day. PPP post-processing later refines this to centimeter-level absolute coordinates.

Survey-in applies only to the base station. It is not required when using NTRIP, because InaCORS reference stations already have precisely known coordinates — the NTRIP rover receives absolute positions directly.

### Quality Control Through Check Points

You cannot verify accuracy by measuring the same points you used to establish accuracy. This circular logic hides systematic errors. Check points solve this problem by providing independent validation — points you measure with the same precision as ground control points but never use in processing.

Think of check points as the answer key for a test. You solve the photogrammetric transformation using your ground control points, then check your solution against known positions you held back. The difference between predicted and actual check point coordinates reveals your system's true accuracy. If check point errors stay below 5cm, your velocity measurements will maintain acceptable uncertainty. If errors exceed 10cm, something went wrong — base position, satellite geometry, atmospheric conditions, or measurement procedures.

This independent validation provides confidence that your system works correctly and quantifies the uncertainty in your final discharge estimates.

---

## TABLE OF CONTENTS

### DAY-BEFORE SETUP
1. [Software Setup](#1-software-setup)
2. [Base Station Preparation](#2-base-station-preparation)
3. [Equipment Check](#3-equipment-check)

### FIELD DAY
4. [Base Station Setup & Survey-In](#4-base-station-setup--survey-in)
5. [Check Points](#5-check-points)
6. [Camera & Control Points](#6-camera--control-points)
7. [Water Level Survey](#7-water-level-survey)
8. [Point Collection](#8-point-collection)
9. [Cross-Section Survey](#9-cross-section-survey)
10. [End of Day](#10-end-of-day)

### POST-PROCESSING
11. [Post-Processing & Coordinate Correction](#11-post-processing--coordinate-correction)

### APPENDICES
- [A. GNSS Master Setup](#appendix-a-gnss-master-setup)
- [B. SW Maps Configuration](#appendix-b-sw-maps-configuration)
- [C. Base Station u-center Config](#appendix-c-base-station-u-center-config)
- [D. Calibration Video and GCP Reference Photo](#appendix-d-calibration-video-and-gcp-reference-photo)
- [E. Troubleshooting](#appendix-e-troubleshooting)
- [F. AUSPOS Submission](#appendix-f-auspos-submission)
- [G. CSRS-PPP Submission](#appendix-g-csrs-ppp-submission)
- [H. GAPS Submission](#appendix-h-gaps-submission)
- [I. Survey Equipment Rental in Jakarta](#appendix-i-survey-equipment-rental-in-jakarta)

---

## SURVEY SUCCESS CRITERIA

Every field day must meet these thresholds. Missing any single criterion compromises data quality and invalidates the survey. These are not suggestions — they are requirements derived from error propagation analysis in photogrammetric velocity measurements.

- [ ] RTK FIX maintained throughout survey
- [ ] Base station online and transmitting RTCM corrections entire duration
- [ ] Check point drift ≤3cm H, ≤4cm V
- [ ] Min 12 satellites, PDOP ≤2.5
- [ ] Base station logging RINEX continuously for PPP (minimum 2 hours, 6-8 hours recommended)

**Why These Thresholds:** RTK FIX ensures centimeter accuracy. If the rover drops to FLOAT solution even briefly, that measurement degrades to 10-50cm accuracy. Correction interruptions — base station failure, radio link loss — force the rover back to autonomous mode (2-10 meter accuracy). Check point drift exceeding 3cm indicates systematic problems with corrections or atmospheric modeling. PDOP above 2.5 means poor satellite geometry that amplifies measurement errors. Fewer than 12 satellites reduces redundancy and increases vulnerability to signal obstructions.

---

## QUALITY GATES

**You must verify these conditions before saving each point.** The software can display good-looking numbers while the underlying solution remains unreliable. These gates prevent collecting data that appears acceptable in the field but fails during post-processing.

**Standard Environment:** RTK FIX ≥10s, PDOP ≤2.5, Sats ≥12, Precision ≤2cm H/3cm V
**Canal Environment:** RTK FIX ≥10s, PDOP ≤3.0, Sats ≥10, Precision ≤4cm H/6cm V

**Why Different Standards:** Canal environments often present challenging satellite visibility due to vegetation, terrain, or structures. The relaxed thresholds acknowledge these constraints while maintaining acceptable accuracy for discharge measurements. Standard environments should achieve optimal accuracy since nothing prevents it. Applying canal thresholds in open environments wastes the opportunity for better precision.

**Understanding PDOP:** Position Dilution of Precision (PDOP) measures satellite geometry quality. PDOP multiplies your receiver's base precision to produce actual position error. With 1cm receiver precision and PDOP of 2.5, expect ~2.5cm actual error. PDOP above 6 means satellites cluster in one part of the sky — weak geometry that amplifies errors. PDOP below 2 indicates excellent satellite distribution across the sky dome.

**Why 10 Seconds:** RTK solutions can briefly achieve FIX status, then lose it. Requiring 10 seconds of stable FIX ensures the solution is robust, not a momentary convergence. This prevents recording points just as the solution degrades.

---

# DAY-BEFORE SETUP

Testing at home prevents discovering problems in the field. Every connection point in this system can fail — USB cables, mock location permissions, coordinate system settings, quality threshold configurations, base station configuration, radio links. Finding failures at your desk costs minutes. Finding them at a remote river site costs hours and potentially invalidates the field day.

## 1) Software Setup

### Why This Matters

The positioning chain flows from the base station through a radio link to the rover to GNSS Master to SW Maps. A misconfiguration anywhere in this chain breaks the entire system. USB debugging must be enabled or Android blocks the connection. Mock location must designate GNSS Master or the operating system ignores external GPS data. The coordinate system must match your processing workflow or points end up in the wrong location.

Testing the full system integration reveals these problems before they matter. You want to discover that SW Maps doesn't recognize RTK FIX status while sitting at home with documentation available, not while standing in a river trying to remember obscure settings.

### Android & GNSS Master
- [ ] Install GNSS Master app → [Full setup guide](#appendix-a-gnss-master-setup)
- [ ] Enable Developer Options, Mock Location
- [ ] Test USB connection with rover
- [ ] Verify mock location works with test apps

**Developer Options:** Android hides these settings by default. You must tap Build Number seven times to unlock them. This feels like a hack because it is — Google doesn't want average users enabling features they don't understand. You need these features because you're replacing the phone's internal GPS with survey-grade external positioning.

**Mock Location:** This setting tells Android which app is allowed to override the internal GPS. Without this designation, Android ignores GNSS Master's position data and continues using the phone's internal GPS — which provides 3-10 meter accuracy instead of centimeter-level precision. Verify this works by opening Google Maps and confirming it shows the external receiver's position.

### SW Maps Project
- [ ] Create new project → [Full configuration guide](#appendix-b-sw-maps-configuration)
- [ ] Determine correct UTM zone for your location → [Instructions below](#determining-your-utm-zone)
- [ ] Set CRS to your UTM zone EPSG code (example: EPSG:32748 for UTM 48S)
- [ ] Create survey layers with attributes
- [ ] Test GPS integration with GNSS Master

**Coordinate System Criticality:** Your UTM zone provides metric coordinates for your survey area. Getting this wrong means your points save in the wrong coordinate system — potentially wrong by hundreds of kilometers after transformation. SW Maps remembers this setting per project, so configure it correctly now rather than discovering mismatched coordinates during post-processing.

### Determining Your UTM Zone

The Universal Transverse Mercator system divides Earth into 60 north-south zones, each 6° of longitude wide. Using the correct zone for your location ensures minimal distortion and accurate metric coordinates.

**Find Your UTM Zone:**

1. **Locate your site coordinates** in decimal degrees (use Google Maps: right-click → "What's here?")
   - Example: Sukabumi, Indonesia = -6.9175°, 106.9269°

2. **Calculate UTM zone number** from longitude:
   - Formula: `Zone = floor((Longitude + 180) / 6) + 1`
   - Example: `floor((106.9269 + 180) / 6) + 1 = floor(47.82) + 1 = 48`
   - Or use online calculator: https://www.dmap.co.uk/utmworld.htm

3. **Determine hemisphere:**
   - Positive latitude (north of equator) = North (N)
   - Negative latitude (south of equator) = South (S)
   - Example: -6.9175° = South

4. **Find EPSG code:**
   - Northern hemisphere: `326XX` where XX is the zone number
   - Southern hemisphere: `327XX` where XX is the zone number
   - Example: Zone 48 South = 32748
   - Verify at https://epsg.io/

**Complete Example (Sukabumi, Indonesia):**
- Coordinates: -6.9175°, 106.9269°
- Zone: 48
- Hemisphere: South
- UTM designation: 48S
- EPSG code: 32748
- Full name: WGS 84 / UTM zone 48S

**Important Notes:**
- If your site spans a zone boundary, pick the zone containing most of the site
- Stay within the same zone for all related surveys
- Record the EPSG code in your field notes for reference

### Point Naming Convention

The post-processing script (`orc_survey_prep.py`) classifies each feature by matching a label prefix. **In SW Maps, type the label into the Remarks field of the point** — SW Maps does not expose a per-feature Name field for POINT features, so Remarks is where the label lives. On GeoJSON export, the Remarks value travels into the feature's properties (as `remarks` / `Remarks` / `description` depending on the SW Maps version), and the script picks it up from there.

| Point type | Label pattern | Examples |
|------------|---------------|----------|
| Ground control points | `GCP1`, `GCP2`, ... (sequential) | `GCP1` ... `GCP10` |
| Discharge cross-section stations | `XS1`, `XS2`, ... (traversal order, LB → RB) | `XS1` ... `XS15` |
| Water level edge points | `WL1`, `WL2`, ... (one per bank typical) | `WL1`, `WL2` |
| Camera position | `CAM` (exactly one) | `CAM` |

**No-pole marker (`*` suffix):** append `*` to the label when the point was measured **without** the survey pole — for example, an antenna tapped directly against an elevated GCP target, or the camera position read at the camera mount itself rather than at ground level below it. The prep script strips the `*` and skips pole-length subtraction for that one point. Examples: `GCP5*`, `CAM*`.

The default for every point — GCP, XS, WL, or CAM — is that it **was** measured with the pole, so pole length is subtracted from its elevation. The `*` marker is the only way to bypass pole subtraction. If you measured the camera position with the antenna placed directly at the camera mount, save it as `CAM*`; if you measured some reference point at ground level below the camera (and you'll add the mount height later by hand), save it as `CAM`.

**Check points** (`CP_START`, `CP_NOON`, `CP_END`, or any label starting with `CP`) **are handled specially:** they do not flow into ORC processing (no CSV), but the script automatically reports their horizontal and vertical spread and pairwise distances as a repeatability check — see [Computing the Drift Automatically](#computing-the-drift-automatically) in Section 5.

**Other points are ignored by the script** — camera FOV markers, and any second cross-section used only for water-level documentation. The script reports them as "unrecognized labels" warnings, which is expected. They stay in your GeoPackage for field records but do not flow into ORC processing.

**Why the prefix matters:** the script sorts features into `gcps.csv`, `cross_section.csv`, `water_level.csv`, and `camera_position.csv` purely from the label prefix. A GCP whose Remarks says "Point 3" instead of `GCP3` is skipped with a warning and never reaches the ORC pose fit.

**Numbering:** number sequentially without gaps. The script warns when it sees gaps (e.g. `GCP1, GCP2, GCP4`), because a gap usually means a point was lost or mislabeled.

### Integration Test
- [ ] Full system test: Rover → GNSS Master → SW Maps
- [ ] Verify RTK status appears in SW Maps (once base station is running)
- [ ] Test point collection with quality thresholds

**Full System Verification:** Power on the rover, connect via USB, open GNSS Master, launch SW Maps. You should see satellite count, PDOP values, and precision estimates. Without corrections active, you won't see RTK FIX — but you can verify that the data pipeline works end-to-end. Save a test point and verify all attributes populate correctly.

**Quality Threshold Testing:** Configure SW Maps to reject points that don't meet your quality gates. This prevents accidentally recording poor-quality data when you're focused on field logistics rather than data validation screens.

---

## 2) Base Station Preparation

### Why This Matters

The base station is the foundation of your survey. Its position defines the reference frame for every rover measurement. Configuration errors, logging failures, or power problems at the base invalidate the entire survey day. Prepare and test the base station the day before to catch problems while you can still fix them.

### Base Station Configuration
- [ ] Connect base receiver to computer via USB
- [ ] Launch u-center → [Full configuration guide](#appendix-c-base-station-u-center-config)
- [ ] Verify TMODE3 is set to Survey-in with appropriate time/accuracy thresholds
- [ ] Verify RTCM3 output on UART2 is enabled with required messages
- [ ] Verify raw data logging (UBX-RXM-RAWX, UBX-RXM-SFRBX) is enabled on USB
- [ ] Save configuration to battery-backed RAM so it survives power cycling

**Why Pre-Configure:** Field time is expensive. Configuring the base in the field requires a laptop, cable, and concentration you can't spare while also setting up the rover, antenna, and radio link. Do it at home.

### Verify Required Message Logging
- [ ] Confirm UBX-RXM-RAWX (raw carrier phase) is enabled — this is the critical message for PPP
- [ ] Confirm UBX-RXM-SFRBX (satellite navigation data) is enabled
- [ ] If either is missing, the UBX file will not convert to useful RINEX and PPP will be impossible

**Consequence of Skipping This Check:** Without RAWX/SFRBX logging, you can complete the survey, receive corrections all day, and return home with unusable raw data. You'd have no way to determine absolute coordinates for your base. Verify configuration before every field day.

### Test Base-Rover Radio Link
- [ ] Power on both base and rover with their respective antennas
- [ ] Verify rover receives RTCM corrections over the radio link
- [ ] Confirm correction age on the rover stays below 5 seconds
- [ ] Test at realistic base-rover separation (at least tens of meters, ideally representative of field conditions)

**Radio Range:** Radio range varies with terrain, vegetation, and frequency — typical range is 1-5 km for low-power radios, 10-30 km for higher-power systems. Confirm the link works at the distance you expect in the field.

---

## 3) Equipment Check

Calculate your power budget conservatively — the rover runs 6-8 hours, the Android device 4-6 hours with screen on, and the base station must run 8-12 hours (you want RINEX logging to cover the entire survey).

**Power Systems:**
- [ ] Rover: Full charge
- [ ] Android: 100% + power bank
- [ ] Base station: Full charge + backup battery (8-12 hour runtime)
- [ ] All USB cables tested

**Cable Testing:** Test every cable you'll use by verifying data transfer, not just charging. A cable that charges a device might not support the USB serial communication the rover needs.

**Physical Equipment:**
- [ ] Base tripod, antenna cables, antenna
- [ ] Survey poles (primary + backup), bipod if available
- [ ] Steel tape measure, markers
- [ ] Waterproof notebook, pencils

**Redundancy Philosophy:** Bring backup survey poles. If you drop your primary pole in the river or damage it on rocks, you need a replacement immediately. The same applies to markers, notebooks, and anything else that's small, inexpensive, and critical to operations if lost.

---

# FIELD DAY

## 4) Base Station Setup & Survey-In

This section establishes your correction source — the foundation for all measurements that follow. Deploy the base station first, start survey-in and RINEX logging, then move on to rover setup and check points once corrections are stable.

**Do Not Connect the Rover to NTRIP Simultaneously:** If you run NTRIP on the rover at the same time as the local base station transmits RTCM, the rover will receive two conflicting correction streams. This produces unreliable positions. The rover must use exactly one correction source per session.

### Why Site Selection Matters

Satellite signals travel from space at radio frequencies. These frequencies experience delays when passing through the atmosphere, reflections when bouncing off surfaces, and complete blockage when hitting solid objects. Your base station must receive clean signals from satellites distributed across the sky dome to calculate accurate corrections.

Trees, buildings, vehicles, and terrain create reflections — multipath errors that show up as positions jumping around by several centimeters. Metal objects reflect signals particularly well. Water bodies can cause significant multipath. A poor site selection introduces errors that no amount of processing can remove.

### Site Selection
- [ ] Open sky >15° above horizon, >10m from metal/vehicles
- [ ] Stable ground, accessible for monitoring
- [ ] For canals: High ground >20m from water (or as close as possible)

**Elevation Mask (15°):** Satellites near the horizon transmit signals through more atmosphere — more delay, more error. The elevation angle cutoff rejects these poor-quality signals. Some receivers allow configuring this mask. Keep it at 10-15° for balanced coverage and quality.

**Metal and Water Setback:** Radio waves reflect off conductive surfaces. Park your vehicle 10+ meters away. If that's not possible, place the base on the opposite side from the work area so reflected signals don't contaminate measurements. Position the base well away from canal water — at least 20m if possible — to avoid water surface reflections.

**Accessibility:** You need to monitor this base station periodically throughout the day. If RINEX logging stops, corrections halt, or power fails, you must know immediately. Place the base where you can check it without interrupting survey work.

### Setup Process
- [ ] Connect antenna BEFORE powering base
- [ ] Level tripod, mark exact point
- [ ] Measure antenna height to ARP (3 measurements)
- [ ] u-center configuration → [Detailed setup](#appendix-c-base-station-u-center-config)

**Antenna Connection Order:** GPS receivers can damage their RF front-end if powered on without an antenna connected. The power meant for the antenna reflects back into the receiver and potentially burns out sensitive components. Always connect the antenna before applying power. Always disconnect power before removing the antenna.

**Antenna Reference Point (ARP):** The receiver doesn't measure from the ground — it measures from a specific point in the antenna called the phase center. The ARP marks the bottom of the antenna where you measure height from. Measure from the mark on the ground to the ARP three times and average them. Height errors directly add to elevation errors in your final coordinates.

**Marking the Point:** You might need to return to this exact spot for future surveys or to verify position stability. A paint mark, labeled stake, or precisely described location in photos allows repositioning within centimeters.

### Survey-In Process
- [ ] 30-60 minute survey-in for 0.25m accuracy
- [ ] Monitor: PDOP ≤1.5, Satellites ≥15
- [ ] Record final coordinates in your UTM zone
- [ ] Start RINEX logging (6-12 hours)

**What Survey-In Does:** The base station collects position fixes continuously and averages them. Each individual fix might be wrong by several meters due to atmospheric conditions and satellite errors. But errors are random — sometimes north, sometimes south, sometimes up, sometimes down. Averaging over time cancels these random errors and converges toward true position.

**Duration vs. Accuracy:** A 60-second survey-in produces ~2-5 meter accuracy. Adequate for local relative positioning but poor for absolute coordinates. A 30-minute survey-in achieves ~0.5-1 meter — acceptable for temporary base setups. A 24-hour collection processed with PPP reaches 2-5 cm — required for permanent installations. We use 30-60 minutes for field days because rover accuracy depends more on stable base position than absolute base position. PPP post-processing corrects the absolute position later.

**RINEX Logging:** This raw data file enables PPP post-processing. The receiver saves every satellite observation — carrier phase measurements, pseudoranges, satellite ephemeris data — in a binary format. You'll convert this to RINEX format later for PPP processing. Start logging at the beginning of the day and stop at the end. The longer the observation session, the better the PPP accuracy.

### Rover Setup
- [ ] Power on rover, connect to phone via USB
- [ ] Open GNSS Master, verify rover connected
- [ ] Verify the rover is receiving RTCM corrections from the base over the radio link (correction age <5s)
- [ ] Open SW Maps
- [ ] Wait for RTK FIX — typically 10-60 seconds outdoors once corrections are flowing
- [ ] Verify: RTK FIX, PDOP ≤2.5, Satellites ≥12

**What to Monitor:** Correction age should stay below 5 seconds. If it climbs above 10 seconds, the radio link is intermittent. Above 30 seconds, the RTK solution will degrade to FLOAT. Check radio power, antenna connections, and obstructions between base and rover.

---

## 5) Check Points

Check points provide the only independent validation of your system accuracy. Without them, you're assuming your measurements are correct with no evidence. With them, you can quantify actual error and demonstrate that your data meets accuracy requirements.

### Why We Establish Check Points First

Survey check points at the start of the day, after 4-6 hours, and at the end of the day. This temporal sequence reveals whether your correction source drifts or your RTK solution degrades over time. Atmospheric conditions change throughout the day — ionospheric delays follow solar activity patterns, tropospheric delays respond to temperature and humidity changes. These changing conditions can cause apparent position shifts.

If your check point measurements agree within 3cm across the entire day, your system maintains stable accuracy. If drift exceeds 3cm, something changed — the base physically moved, correction link problems, atmospheric modeling failure, or satellite geometry degradation. You need to identify and correct the problem before using that day's data.

### Establish CP_START
- [ ] 20-50m from survey area, stable high ground
- [ ] RTK FIX for 30 seconds
- [ ] 3 independent 60s measurements
- [ ] Agreement within 1cm H, 2cm V
- [ ] Mark permanently, photograph

**Distance from Survey Area:** Check points should be in representative conditions — similar satellite visibility and multipath environment as your survey points. The 20-50m range achieves this balance. Too close to obstructions and you're not testing real survey conditions. Too far and you might encounter different local conditions.

**Three Independent Measurements:** Measure the point, move the pole completely off the mark, then remeasure. Do this three times, averaging for the site-appropriate duration each time (30s open sky with steady FIX, 60s with partial obstructions, 120s marginal). Calculate the spread in coordinates. If the three measurements don't agree within 1cm horizontal and 2cm vertical, your RTK solution is unstable — either poor satellite geometry, multipath contamination, or insufficient convergence time. Don't proceed with surveying until you resolve this.

**Why This Agreement Matters:** You're testing repeatability — the receiver's ability to measure the same point consistently. If you can't measure one point three times with centimeter agreement, you can't trust any individual measurement to be correct within centimeters. This test validates that your system delivers the precision you need before you invest hours measuring ground control points.

**Permanent Marking:** Drive a stake, spray a paint mark, or create a described position from photos. You'll return to this exact point twice more today. You might return to it on future field days to validate long-term system stability.

### Monitor Throughout Day
- [ ] CP_NOON: Re-measure after 4-6 hours
- [ ] CP_END: Final check before packing
- [ ] Total drift must be ≤3cm H, ≤4cm V

**Interpreting Drift:** Small drift (≤3cm) is normal and acceptable — atmospheric conditions change, satellite geometry evolves, receiver noise is random. Drift in this range doesn't compromise survey quality because it's smaller than your required accuracy threshold.

Drift exceeding 3cm horizontal or 4cm vertical signals problems. The base might have physically moved (tripod settling, ground instability) or the base position calculation might have been wrong. Investigate the cause and decide whether to continue surveying or restart.

**What to Do If Drift Exceeds Limits:** Stop surveying. Return to the base and verify it hasn't moved physically, check the receiver display for RTCM output, satellite count, and position stability. If problems persist, consider restarting the correction setup or postponing the field day.

### Computing the Drift Automatically

You don't have to do the distance math by hand. When the post-processing script (`orc_survey_prep.py`, Phase 4 of `VIDEO_CONFIG_SETUP.md`) sees any points whose label starts with `CP` (e.g. `CP_START`, `CP_NOON`, `CP_END`, or the three individual repeatability measurements you take at CP_START), it automatically reports:

- Total spread: horizontal (`√(ΔE² + ΔN²)` across all CP points) and vertical (max Z − min Z)
- Pairwise distances between every pair of CP points
- A pass/fail against the 3 cm H / 4 cm V gate (prints `OK` or `EXCEEDS GATE`)

The spread values also land in `metadata.yaml` under `check_point_spread` for audit. Note: the 3 cm / 4 cm gate is evaluated on the **raw** survey-in-based coordinates, before the PPP translation — which is correct, because a constant translation shifts all CPs equally and does not change their relative spread. If you want to verify repeatability in the field before leaving the site, you can run the script on a SW Maps export of just the CP points. Otherwise the drift check happens automatically when you run the full script back at the office.

---

## 6) Camera & Control Points

Ground control points tie the camera's pixel coordinate system to real-world UTM coordinates. The transformation quality depends on having well-distributed points with accurately known positions. Poor GCP distribution — clustering in one area or all at similar distances from the camera — creates a weak geometric solution that increases velocity uncertainty.

### Sequence of Operations

Camera profile selection, calibration video capture, and the GPS survey of this section must happen in this order:

1. **Pick the camera profile** — run the on-scene profile comparison test and push the winning profile to the camera. Follow **Phase 1 of `../spring_2026_ID/docs/VIDEO_CONFIG_SETUP.md`**.
2. **Place the GCP markers** in the camera's field of view (Control Points subsection below).
3. **Capture the calibration video** using the profile selected in step 1 and the ORC-OS helper script `orc-calibration-capture`. Follow **Phase 2 of `VIDEO_CONFIG_SETUP.md`**.
4. **Survey the camera position and every GCP marker** with the rover (this section).

Capture the calibration video *before* the GPS survey of the markers, for two reasons: the video must show the markers in their final positions, and you cannot keep the camera running for the hours the GPS survey will take (60+ seconds per point × 8-10 points, plus water level and cross-section work).

### Why GCP Distribution Matters

Imagine trying to level a table using only three points, all on one side. The other side remains unconstrained. GCP distribution follows the same principle. Points around the perimeter of the camera view constrain the transformation across the entire image. Points clustered in one area leave other regions poorly constrained.

Photogrammetric transformation errors increase with distance from the nearest GCP. If you measure five GCPs on the left bank but none on the right bank, velocity measurements on the right side will have higher uncertainty than those on the left. The software can still calculate velocities — but the errors might be 2-3 times larger in unsupported regions.

### Camera Position
- [ ] 5-10m height, 15-45° viewing angle
- [ ] Survey camera position with rover — put `CAM` in the point's Remarks field (exactly one CAM point in the project)
- [ ] Record height, direction, tilt angle

**Why Survey Camera Position:** Knowing the camera's exact position and orientation helps to reconstruct the scene when sorting through GIS points later. Ensuring that you have points for the camera and field of view can help you spot any survey locations that are outside the camera's view, etc.

**Recording Geometry:** Note the camera height above ground, compass direction it faces, and tilt angle. These parameters help reconstruct the viewing geometry during processing and support quality control checks. If calculated GCP positions don't align with observed camera geometry, something went wrong — either the GCP measurements or the processing.

### Control Points
- [ ] Confirm the selected camera profile is live on the camera (Phase 1 of `VIDEO_CONFIG_SETUP.md` complete)
- [ ] Place 6+ visible targets in camera FOV (aim for 8-10 for a robust pose fit)
- [ ] Take a numbered reference photo of the markers (used later for GCP-to-pixel matching — see [Appendix D](#appendix-d-calibration-video-and-gcp-reference-photo))
- [ ] Capture the calibration video via **Phase 2 of `VIDEO_CONFIG_SETUP.md`** — do this before surveying the markers
- [ ] Survey each marker with the rover after the calibration video is in hand
- [ ] Save each marker to the **Ground Control Points** layer. Put the label (`GCP1`, `GCP2`, ...) in the point's Remarks field, in the order you measure them, matching the numbering on the reference photo. Append `*` to the label if the point was measured without the pole ([naming convention](#point-naming-convention))

**Minimum Six Points:** Photogrammetric transformation solves for camera position, orientation, and lens distortion. This requires at least 6 ground control points with known 3D coordinates. More points improve the solution robustness and allow detecting outliers. Aim for 8-10 GCPs for reliable transformation. Having extras also allows you to discard points that don't resolve well in configuration.

**Survey After the Calibration Video:** The calibration video must show the markers in their final positions. Survey the targets after recording because you'll spend 60+ seconds per point and can't leave the camera running that long. This sequence also ensures the video captures representative flow conditions while the survey achieves required precision.

**Target Visibility:** Each target must be clearly identifiable in the video and accurately measurable in the field. High-contrast colored panels (orange, white, or checkerboard patterns) work well. Retroreflective tape improves visibility. Position targets on stable surfaces — rocks, concrete, driven stakes — not vegetation that might move in the wind.

---

## 7) Water Level Survey

Water surface elevation provides the reference datum for all cross-section measurements and enables converting surveyed bed elevations into flow depths. This simple measurement is surprisingly important — a 2cm error in water level produces a 2cm error in calculated depth for every point in the cross-section.

**Relationship to `h_ref`:** The water level measured at (or as close as possible to) the time of the calibration video capture becomes `h_ref` in the video configuration — the water-surface elevation that ORC-OS anchors the cross-section to. In Phase 4, `orc_survey_prep.py` derives `h_ref` by averaging the pole-adjusted `WL` survey points automatically, so the WL points you measure here *are* `h_ref` — no separate reading or CLI argument is needed as long as the WL survey is captured near video time. Pass `--h-ref` to the script explicitly only when the video was captured at a different stage than the WL survey (the script will warn if a user-supplied `--h-ref` diverges from the WL mean by more than 0.5 m). If the water level drifts materially between the calibration video capture and this survey, re-measure at a time closer to the video.

### Why Water Level Accuracy Matters

Discharge calculations integrate velocity across the cross-sectional area. Area depends on width (easy to measure accurately) and depth (depends on bed elevation and water surface elevation). If your water level measurement is wrong by 5cm, every depth value is wrong by 5cm, and the entire cross-sectional area shifts by channel_width × 0.05m. For a 10m wide channel, that's 0.5 m² of area error, which translates directly to discharge error.

### Setup
- [ ] Identify stable water level measurement point
- [ ] Use staff gauge or direct measurement method
- [ ] Record water surface conditions (calm/turbulent)

**Stable Measurement Location:** Avoid turbulent zones, surface boils, eddy lines, or wave action. Find a calm section where the water surface stays relatively level. In rivers with significant turbulence, you might need to average multiple measurements or accept higher uncertainty.

**Surface Conditions:** Note whether the water is calm, choppy, or turbulent. This metadata helps interpret measurement uncertainty and explains discrepancies during quality control. A ±2cm measurement in calm water is more reliable than ±2cm in turbulent conditions where the surface varies by 5-10cm.

### Measurement
- [ ] Survey water surface elevation with rover pole
- [ ] **Note depth on pole**, maintain RTK FIX
- [ ] Save to the **Water Level** layer with `WL1`, `WL2`, ... in the Remarks field (one per bank typical — [naming convention](#point-naming-convention))
- [ ] Take multiple measurements if water is moving
- [ ] Document measurement method and accuracy

**Pole Depth Recording:** You're measuring the water surface, not the pole tip. Hold the pole vertically with the tip submerged some distance below the surface. Note exactly where the water line crosses the pole. Measure this depth later with a tape measure. The water surface elevation equals the surveyed pole position minus the pole height measurement plus the depth below water.

Calculate the water level in azimuthal altitude (meters): `Water_Surface_Elevation = GPS_Position_Z - Pole_Height + Depth_Below_Surface`. Altitude (Z) will be displayed by default in Azimuth meters in SWMaps, so you can just subtract the pole height and then add back the submerged pole depth to get water surface level.

**RTK FIX Requirement:** This measurement needs the same accuracy as ground control points. Wait for stable RTK FIX, verify PDOP ≤2.5 and satellites ≥12, then average for the site-appropriate duration (30s open sky with steady FIX, 60s partial obstructions, 120s marginal). Don't shortcut this measurement because it affects every depth calculation.

**Multiple Measurements:** If the water surface moves (waves, turbulence, fluctuations), take 3-5 measurements and average them. This reduces the impact of instantaneous surface variations. Note the range of measurements as an uncertainty estimate.

---

## 8) Point Collection

Every point you save becomes part of your dataset. There's no "fixing" poor-quality points during post-processing — the errors are baked in. Quality gates prevent saving data that looks acceptable on-screen but contains hidden problems that emerge during analysis.

### Why Quality Gates Matter

RTK receivers display position information continuously, updating every second. These displays show positions even when the solution is poor — FLOAT mode with 50cm accuracy or autonomous mode with 5m accuracy. The coordinates appear on-screen with the same confidence as centimeter-accurate FIX mode. Nothing in the display says "this is wrong" — you must check solution status, PDOP, satellite count, and precision estimates to know whether the position is reliable.

Quality gates enforce these checks. Configure SW Maps to require RTK FIX, PDOP ≤2.5, satellites ≥12, and precision ≤2cm horizontal before allowing point saves. This prevents recording bad data when you're distracted by field logistics and not watching the status indicators carefully.

### Quality Requirements
- [ ] All quality gates met (see top of document)
- [ ] **Averaging is active in SW Maps and set to the correct duration:** 30s open sky with a steady FIX; 60s in canal environments or with partial obstructions; 120s in marginal conditions. Verify on the first point of the day and any time you change the project configuration; the SW Maps setting is in Appendix B. Do not tap Save until the full averaging period has elapsed — don't shortcut when FIX status appears early.
- [ ] Pole bubble centered, measure height each shot

**Averaging Time:** RTK positions jump around by ±1-2cm even in FIX mode due to remaining atmospheric noise, multipath, and receiver noise. Averaging reduces this scatter by roughly a factor of `sqrt(N)` over N samples — so going from 30s to 60s buys about 0.3cm of noise reduction, which is well below RTK's baseline precision. In open-sky conditions with a FIX that has already been stable for 10+ seconds, 30s of averaging is sufficient. Step up to 60s in canal environments or sites with partial obstructions, and 120s only when conditions are marginal (poor PDOP, borderline satellite count, known multipath).

Don't shortcut the averaging time. The software might achieve FIX status after a few seconds, but the full averaging period is what keeps results repeatable — it's also what protects you against a flaky fix you haven't noticed yet.

**Pole Bubble:** Survey poles include a bubble level. Center it precisely before saving the point. A tilted pole introduces horizontal position error and elevation error. A 2m pole tilted 5° displaces the tip by ~17cm horizontally — far beyond your accuracy target. Keep the pole vertical.

**Measure Pole Height Every Shot:** Pole height measures from the GPS antenna to the pole tip. This varies slightly depending on how you configure the pole sections. Measure it with a tape measure before each point or at minimum verify it hasn't changed. A 1cm error in pole height produces a 1cm elevation error in the final coordinate.

### Standard Protocol
- [ ] Verify RTK FIX ≥10 seconds
- [ ] Check precision estimates in SW Maps
- [ ] Record all required attributes
- [ ] If conditions fail: wait 2min → move 2-3m → retry

**Precision Estimates:** SW Maps displays horizontal and vertical precision values calculated by the receiver. These represent the receiver's confidence in its position solution based on satellite geometry, signal quality, and correction age. Precision ≤2cm horizontal and ≤3cm vertical indicates good conditions. Higher values suggest problems even if you have RTK FIX status.

**Failure Recovery:** Sometimes a location has poor satellite visibility — tree cover, terrain shadowing, buildings. The receiver can't achieve FIX or maintains marginal quality. Wait 2 minutes to see if conditions improve as satellites move. If not, move 2-3 meters to escape multipath or obstruction issues. If problems persist, that location might not be measurable with your current setup — document it and consider an alternative GCP location.

**What to record per point:** the only field you fill in by hand is the point's **Remarks** value — the label from the [naming convention](#point-naming-convention), with a trailing `*` if the point was measured without the pole. SW Maps automatically records measurement time, PDOP, satellite count, horizontal/vertical precision, and fix status with each save.

---

## 9) Cross-Section Survey

Cross-section surveys map the channel bed geometry from left bank to right bank. This data supports discharge calculations, validates rating curves, and documents channel changes over time. The survey accuracy requirements match those for ground control points — centimeter-level precision for reliable results.

### Why Systematic Collection Matters

You're creating a spatial model of the channel bed. Models work best with evenly spaced, high-quality data points. Clustering measurements in easy-to-reach areas while skipping difficult sections creates gaps that interpolation must fill. These gaps introduce uncertainty. Systematic spacing ensures the model accurately represents the bed geometry without artifacts from irregular sampling.

### Setup
- [ ] Establish LB/RB reference points on stable ground
- [ ] Plan station spacing (1-2m typical)
- [ ] Document section ID, flow conditions
- [ ] Plan to conduct two cross sections — one for discharge and another for water level

**Reference Points:** Mark clear left bank and right bank endpoints. Survey these with the rover to establish precise coordinates. They serve as anchor points for the cross-section and enable returning to the same transect line in future surveys. If you're monitoring temporal changes, you need to measure the same cross-section each time — these reference points make that possible.

**Station Spacing:** Choose spacing based on bed complexity. A uniform, smooth bed might need only 2m spacing. A complex bed with boulders, steps, or vegetation needs tighter spacing (1m or less) to capture features adequately. In the deepest part of the channel where velocity and flow are highest, tighter spacing improves accuracy since this zone contributes most to discharge.

**Flow Conditions:** Record whether the water is low, medium, or high flow, and whether it's rising or falling. This context helps interpret the discharge measurements and relate them to other hydrological data. Note any unusual conditions — debris accumulation, ice, aquatic vegetation — that might affect either the survey or the flow.

### Collection Method: RTK Wading

The cross-section method used here is RTK wading — walk the transect with the rover pole, measuring bed elevation at each station. Use this for shallow, safe rivers where you can wade across. If the river is too deep, fast, or dangerous to wade, use the instrumented **shuttle** instead of the RTK rover for the cross-section; this document does not cover shuttle operation.

#### Collection
- [ ] Walk LB → RB systematically
- [ ] Capture all water levels at both banks
- [ ] Each station: verify quality gates, then average for the site-appropriate duration (30s open sky with steady FIX, 60s partial obstructions, 120s marginal)
- [ ] Save to the **Discharge Cross Section** layer with `XS1`, `XS2`, ... in the Remarks field, in the order you walk them (LB → RB). Append `*` to the label if the point was measured without the pole ([naming convention](#point-naming-convention))
- [ ] Record water depth at each station (for cross-check against computed depth)
- [ ] Measure pole height tip-to-ARP each shot

**Systematic Traverse:** Start at left bank and walk toward right bank, measuring at planned intervals. Don't skip stations because they're difficult to reach or in deep water. Those difficult stations often represent important geometric features. If a station is truly impossible to measure safely using the pole, switch the whole cross-section to the shuttle rather than mixing methods.

**Quality Verification:** Check RTK FIX status, PDOP, and satellite count before every point. Don't assume conditions remain good just because the previous point worked. Satellite geometry changes continuously, and local obstructions affect each position differently.

**Water Depth Recording:** At each station in the wetted channel, note the depth from the water surface to the bed. This provides redundant information — you're also calculating depth from the difference between water surface elevation and surveyed bed elevation. The two methods should agree within a few centimeters. If they don't, you've found a measurement error to investigate.

**Station Numbering:** Walk left bank → right bank and number stations as you go (`XS1` at LB, increasing toward RB). The point name *is* the station number — no separate attribute needed. The script sorts by the numeric suffix, so `XS2` always comes before `XS10` even if you saved them out of order.

---

## 10) End of Day

The survey isn't complete until you've verified data quality, backed up files, and documented any deviations from standard procedure. Leaving the field site with unverified data means discovering problems when you can't return to fix them.

### Final Checks
- [ ] Re-measure CP_END, calculate total drift
- [ ] **Stop RINEX logging on the base station, record end time**
- [ ] Export SW Maps data (CSV + geopackage)
- [ ] Multiple backups on different devices
- [ ] Document any deviations from protocol

**Check Point Verification:** The CP_END measurement tells you whether your system maintained accuracy throughout the day. Compare it to CP_START coordinates. If drift exceeds 3cm horizontal or 4cm vertical, you have a problem that requires investigation. Don't wait until you're back at the office to discover this — check it while you're still on-site with the equipment available to diagnose issues.

**RINEX Logging:** Stop the logging and safely save the file. This raw data enables PPP processing to determine accurate base coordinates. Handle the file carefully — it's irreplaceable.

**Data Export:** SW Maps stores data in an internal database. Export it to CSV (human-readable, easy to process) and native GeoPackage format (preserves coordinate system metadata and attributes). Save both formats. CSV provides compatibility with generic processing tools. GeoPackage preserves spatial information correctly for GIS software.

**Multiple Backups:** Copy the exported files to at least two separate devices immediately — Android storage, USB drive, laptop, cloud storage. Memory cards fail. Phones get dropped in rivers. Having multiple backups means no single failure loses your day's work. Don't wait until evening at the hotel — back up on-site before leaving.

**Deviation Documentation:** If anything didn't go according to plan — abbreviated averaging times, relaxed quality thresholds, skipped check points, base station interruptions, radio link loss — document it in writing while the details are fresh. These notes explain data anomalies during processing and help assess whether the data remains usable for its intended purpose.

---

# POST-PROCESSING

## 11) Post-Processing & Coordinate Correction

With a local base station, you need PPP post-processing to transform your field data from local relative accuracy to global absolute accuracy. The base station survey-in process provided ~0.5-1 meter coordinates adequate for RTK corrections, but you need centimeter-level absolute coordinates for long-term monitoring and data integration with other surveys.

### Why Post-Processing Matters

Precise positioning services use reference station networks and global satellite orbit and clock corrections to calculate your base station position within 2-5cm anywhere on Earth. This accuracy enables combining data from multiple surveys, integrating with existing geodetic infrastructure, and detecting long-term position changes at monitoring sites.

Without post-processing correction, your survey has excellent internal consistency — points measured relative to each other are accurate to 1-2cm — but unknown absolute position. With precise positioning, the entire survey has known global coordinates that support integration with other datasets and temporal analysis.

### Workflow Overview

1. Convert the base station's UBX raw data file to RINEX (Step 1 below)
2. Submit the RINEX file to a PPP service and record the corrected base coordinates (Step 2 below)
3. Hand off to the video configuration workflow (Step 3 below): run `orc_survey_prep.py` on the SW Maps GeoJSON, then apply the PPP translation to the output CSVs. Follow **Phase 4 of `../spring_2026_ID/docs/VIDEO_CONFIG_SETUP.md`** for the commands and cross-checks.

---

## Step 1: Convert UBX to RINEX

Your base station recorded raw observations in u-blox UBX format. This proprietary binary format works with u-blox software but isn't compatible with PPP services. RINEX (Receiver Independent Exchange Format) provides a standardized format that all PPP services accept.

### Using RTKLIB CONVBIN (Command Line)
- [ ] Open command prompt/terminal in directory with UBX file
- [ ] Run: `convbin -od -os -oi -ot -f 1 your_file.ubx`
  - `-od`: Output observation data (.obs)
  - `-os`: Output satellite ephemeris (.nav)
  - `-oi`: Output ionosphere parameters
  - `-ot`: Output time parameters
  - `-f 1`: RINEX version 1 format
- [ ] Alternative for specific time range: `convbin -od -os -ts 2024/11/14 10:00:00 -te 2024/11/14 18:00:00 your_file.ubx`
- [ ] Verify .obs and .nav files created successfully

**What These Flags Mean:** The CONVBIN command extracts different data types from the binary UBX file. Observation data (-od) contains the raw measurements from satellites. Ephemeris data (-os) contains satellite orbit predictions. Ionosphere and time parameters support atmospheric modeling. PPP services need all these data types to process your position accurately.

**Time Range Selection:** If your UBX file contains more than the survey session — for example, you left the receiver running overnight — you can extract only the relevant time range. This reduces file size and processing time. Use GPS time, not local time, for the start and end parameters.

**File Verification:** Check that both .obs and .nav files were created and contain data. Open them in a text editor — RINEX files are human-readable. You should see headers describing the receiver, antenna, and position, followed by rows of observation data. Empty files or files containing error messages indicate conversion problems.

### If CONVBIN Fails - Try RTKCONV GUI
- [ ] Launch RTKCONV, Input File: select .ubx file
- [ ] Options → Set "Input Format" to "u-blox UBX"
- [ ] Set "Output Format" to "RINEX OBS/NAV"
- [ ] Click Convert

**GUI Alternative:** The graphical version of CONVBIN provides the same functionality with a visual interface. Some users find it easier for occasional use. The command-line version excels for batch processing multiple files or integrating into automated workflows.

### Troubleshooting
- [ ] Ensure UBX file contains RXM-RAWX and RXM-SFRBX messages
- [ ] Try different RINEX versions (-f 2 or -f 3) if conversion fails
- [ ] Check file permissions and disk space

**Required Messages:** RXM-RAWX contains raw carrier phase measurements — the core data PPP needs. RXM-SFRBX contains satellite navigation data. If your base station wasn't configured to log these messages, the UBX file won't convert to useful RINEX. Verify the base station configuration before your next field day.

**RINEX Versions:** Version 3 supports modern multi-constellation GNSS better than version 2. However, some older PPP services only accept version 2. Try version 3 first, fall back to version 2 if the PPP service rejects the file.

---

## Step 2: Precise Positioning Service Processing

Precise positioning services process your base station observations to determine accurate global coordinates. These services use precise satellite orbit and clock products combined with reference station networks to achieve 2-5cm absolute accuracy. Make sure that you select a provider that serves your geographic area. AUSPOS is a service provided by the Australian Government that serves southeast Asia.

### Understanding AUSPOS Processing

AUSPOS uses a network-based approach that combines your observations with data from up to 15 nearby reference stations from the IGS (International GNSS Service) and APREF (Asia-Pacific Reference Frame) networks. This differential processing method compares your measurements against known reference positions, using precise satellite products to model errors.

The key distinction: AUSPOS uses both precise satellite products AND a reference station network, which provides faster convergence and better accuracy for the Asia-Pacific region compared to standalone Precise Point Positioning (PPP) services that use only satellite products.

**Important Limitation:** AUSPOS processes GPS L1/L2 observations only. Your u-blox ZED-F9P receiver logs multi-GNSS data (GPS, GLONASS, Galileo, BeiDou), but AUSPOS ignores non-GPS observations during processing. This GPS-only approach still achieves excellent accuracy for the application.

### Submit for Processing (Indonesia Location)

**AUSPOS (Recommended for Asia-Pacific):** Upload RINEX to https://www.ga.gov.au/auspos
  - Network-based processing using APREF + IGS reference stations
  - Optimized for Indonesia and Southeast Asia region
  - Processes GPS L1/L2 dual-frequency data (other constellations ignored)
  - Free service provided by Geoscience Australia
  - **Antenna Selection:** Choose closest match from available options:
    - TRM29659.00 (Trimble multiband, good generic choice)
    - SEPCHOKE_MC (Septentrio choke ring, multiband)
    - LEIAT504GG (Leica multiband)
    - TWIVC6150 (Tallysman multiband)
    - Or select "Unknown" if no close match available
  - **Antenna Height:** Measure from ground to antenna phase center (bottom of antenna)

**Alternative Services (True PPP with Multi-GNSS):**

**CSRS-PPP (Natural Resources Canada):** https://webapp.csrs-scrs.nrcan-rncan.gc.ca/geod/tools-outils/ppp.php
  - True PPP with Ambiguity Resolution (PPP-AR) - fastest convergence
  - Multi-GNSS: GPS + GLONASS + Galileo
  - Sub-centimeter accuracy in <1 hour with PPP-AR
  - Best for shorter sessions (<4 hours)
  - Multiple product options (ultra-rapid, rapid, final)

**GAPS (University of New Brunswick):** https://gaps.gge.unb.ca
  - True PPP methodology
  - Multi-GNSS: GPS + GLONASS + Galileo
  - Academic service with well-documented algorithms
  - Best for cross-validation and research applications

**Processing Options:** Static, minimum 2-hour session (6-8 hours recommended, 24-hour optimal for best accuracy)

**Expected Accuracy:**
- AUSPOS (6-8 hours): 2-5cm horizontal, 5-10cm vertical
- CSRS-PPP (6-8 hours): 2-4cm horizontal, 3-6cm vertical
- CSRS-PPP with PPP-AR (<1 hour): Sub-centimeter horizontal
- GAPS (6-8 hours): 2-3cm horizontal, 3-5cm vertical

**Why AUSPOS for Indonesia:** Geoscience Australia operates and uses reference stations across the Asia-Pacific region (APREF network). This regional optimization provides excellent results for Southeast Asian locations. The service is free, reliable, and has processed over 1 million surveys globally. Research studies show AUSPOS performs particularly well in the Asia-Pacific region compared to global-only services.

### When to Use Each Service

**Use AUSPOS (Default) When:**
- Surveying in Indonesia, Southeast Asia, or Asia-Pacific region
- Following standard workflow with 6-8 hour base station sessions
- Want proven reliability with regional optimization
- GPS-only processing is sufficient for application needs

**Use CSRS-PPP When:**
- Survey sessions are shorter (<4 hours) and need fastest convergence
- Want to leverage multi-GNSS (GPS+GLONASS+Galileo) for better accuracy
- Need PPP-AR (Ambiguity Resolution) for sub-centimeter results in <1 hour
- AUSPOS is experiencing processing delays (>24 hours)
- Research or monitoring applications requiring multi-constellation data

**Use GAPS When:**
- Cross-validating AUSPOS results with independent service
- Academic research requiring well-documented PPP algorithms
- Algorithm transparency is important for publication or analysis
- Teaching or learning about PPP methodology

**Multi-GNSS Advantage:** Services like CSRS-PPP and GAPS that process multi-GNSS data can achieve 30-40% faster convergence and 18-30% better accuracy compared to GPS-only processing. For short sessions (<4 hours) or challenging observing conditions, multi-GNSS provides substantial benefits.

**Antenna Selection:** Precise positioning accuracy depends on knowing the antenna phase center — the electrical point where the antenna measures signals. This point varies by antenna model and frequency. Selecting the correct antenna model applies proper phase center corrections. If you can't find your exact model, choose a similar multiband antenna or "Unknown" — this degrades accuracy slightly (few millimeters) but remains better than wrong antenna selection.

**Antenna Height Accuracy:** Measure from your ground mark to the bottom of the antenna (the ARP) with millimeter precision. A 1cm error in antenna height produces a 1cm error in vertical coordinate. This measurement matters more for vertical accuracy than any other parameter you enter.

**Session Duration:** Precise positioning accuracy improves with observation time. A 2-hour session achieves ~5cm accuracy. A 6-hour session reaches ~3cm. A 24-hour session hits 2cm or better. Longer observations average out more atmospheric variations and satellite geometry changes. For permanent base stations, invest the time for 24-hour sessions. For temporary setups, 6-8 hours provides good accuracy with reasonable processing time.

### Service Comparison Table

| Feature | AUSPOS | CSRS-PPP | GAPS |
|---------|--------|----------|------|
| **Provider** | Geoscience Australia | NRCan Canada | Univ. New Brunswick |
| **Processing Method** | Network-based | True PPP with PPP-AR | True PPP |
| **Constellations** | GPS only (L1/L2) | GPS + GLO + GAL | GPS + GLO + GAL |
| **Accuracy (6-8hr)** | 2-5cm H, 5-10cm V | 2-4cm H, 3-6cm V | 2-3cm H, 3-5cm V |
| **Convergence (<1hr)** | N/A | Sub-cm (with PPP-AR) | Not specified |
| **Regional Optimization** | Asia-Pacific (APREF) | Global | Global |
| **Processing Time** | 1-4 hours | 2-8 hours | 2-6 hours |
| **Best For** | Indonesia/SEA surveys | Fast convergence | Cross-validation |
| **Cost** | Free | Free | Free |
| **Documentation** | [Appendix F](#appendix-f-auspos-submission) | [Appendix G](#appendix-g-csrs-ppp-submission) | [Appendix H](#appendix-h-gaps-submission) |

**Key:** H = Horizontal, V = Vertical, GLO = GLONASS, GAL = Galileo, PPP-AR = PPP with Ambiguity Resolution

All services accept RINEX files from your u-blox ZED-F9P receiver and provide adequate accuracy for river monitoring applications. The same RINEX file works for all services — submit to multiple services for cross-validation if desired.

### Record Processing Results
- [ ] Corrected coordinates: E_corrected, N_corrected, Z_corrected (in your UTM zone)
- [ ] Survey-in coordinates: E_survey, N_survey, Z_survey
- [ ] Calculate translation: ΔE = E_corrected - E_survey, ΔN = N_corrected - N_survey, ΔZ = Z_corrected - Z_survey

**Understanding the Translation:** Your rover measurements have centimeter accuracy relative to the survey-in base coordinates. The survey-in coordinates are wrong by ~0.5-1 meter in absolute terms. Precise positioning processing provides the true base coordinates. The difference between these coordinate sets represents the absolute error in your survey-in position.

You don't reprocess the RTK data — you simply translate all coordinates by this constant offset. This works because RTK relative accuracy is excellent even when the base coordinate is wrong. Adding the translation shifts everything to the correct absolute position while preserving the internal geometry.

**Coordinate Systems:** Processing services return coordinates in WGS84 geographic (latitude, longitude). Convert these to your UTM zone using a coordinate conversion tool or QGIS. This matches the coordinate system you used during field collection and simplifies the correction process. Use the same EPSG code you determined in Section 1.

**Equipment Compatibility Note:** Your u-blox ZED-F9P receiver logs observations from GPS, GLONASS, Galileo, and BeiDou constellations simultaneously. The RINEX file contains all constellation data. AUSPOS processes GPS L1/L2 only, ignoring other constellations. CSRS-PPP and GAPS process multi-GNSS data (GPS+GLONASS+Galileo), which can improve accuracy and convergence time by 18-40% compared to GPS-only processing. The same RINEX file works for all services — the processing service determines which constellations to use.

---

## Step 3: Hand-Off to the Video Configuration Workflow

From here, the survey procedure ends and the video configuration procedure takes over. Follow **Phase 4 of `../spring_2026_ID/docs/VIDEO_CONFIG_SETUP.md`** ("Office: Survey Data Prep"). Phase 4 drives the helper script `survey/orc_survey_prep.py`, which reprojects your GeoJSON export to your target UTM zone, subtracts pole length from GCP and cross-section elevations, and produces `gcps.csv`, `cross_section.csv`, `camera_position.csv`, `water_level.csv`, and `metadata.yaml`.

For a base station survey, one extra step is required that the NTRIP workflow does not need: **applying the PPP translation**. Your CSVs come out of the prep script in survey-in-based UTM coordinates, accurate to 1-2 cm relative but off by ~0.5-1 m in absolute position. The translation you calculated below shifts them to PPP-corrected absolute coordinates.

### Apply the PPP Translation

Calculate the translation from your PPP-corrected base coordinates and the original survey-in coordinates:

- ΔE = E_corrected − E_survey
- ΔN = N_corrected − N_survey
- ΔZ = Z_corrected − Z_survey

Record these three values in `metadata.yaml` for audit. Then add the offsets to every row of the CSVs produced by `orc_survey_prep.py` — add ΔE to `x`, ΔN to `y`, ΔZ to `z`. The easiest way is a short script (a few lines of Python, or `awk` on the command line) applied to each of the four CSVs. No QGIS work is needed.

Why this works: RTK relative accuracy is excellent even when the base coordinate is wrong. Adding a constant offset preserves the internal geometry while shifting everything to the correct absolute position.

### Hand-Off Checklist

- [ ] UBX → RINEX conversion completed (Step 1)
- [ ] PPP result received; ΔE, ΔN, ΔZ recorded
- [ ] SW Maps GeoJSON exported, every ORC-consumed feature named per the [Point Naming Convention](#point-naming-convention) (`GCP1`, `GCP2`, ...; `XS1`, `XS2`, ...; `WL1`, `WL2`; `CAM`)
- [ ] GeoPackage archived for long-term records (see [End of Day](#10-end-of-day))
- [ ] Open `VIDEO_CONFIG_SETUP.md` and start at Phase 4 with the GeoJSON in hand
- [ ] Apply the PPP translation to the prep-script CSVs before proceeding to Phase 5

### Validation

After applying the translation, sanity-check the check-point layer. The three CP measurements (START, NOON, END) should still agree within 3 cm after correction — a constant translation shifts them all equally, so the relative drift between them does not change. If you see larger drift than before, the translation was applied incorrectly (wrong sign, wrong CRS, or applied twice).

Phases 5–7 of `VIDEO_CONFIG_SETUP.md` cover authoring the ORC-OS video configuration, activating the daemon, and validating. This survey document ends once the translated CSVs are ready for Phase 5.

---

# APPENDICES

## Appendix A: GNSS Master Setup

GNSS Master bridges the gap between your survey-grade rover receiver and consumer Android apps like SW Maps. Android devices expect GPS data in NMEA format through specific channels. The rover outputs UBX binary format through USB. GNSS Master translates between these systems and provides the mock location that overrides Android's internal GPS.

### Android Preparation

**1) Developer Options:**
   - Settings → About Phone → Tap Build Number 7x
   - Settings → Developer Options → Enable USB Debugging
   - Select Mock Location App → GNSS Master

**Why Developer Options:** Android hides advanced settings that most users shouldn't change. Enabling USB Debugging allows apps to communicate with external devices through USB. Mock Location permission lets an app replace the phone's GPS data — normally used for testing GPS apps, but essential for using external receivers.

**2) Permissions:**
   - Settings → Apps → GNSS Master → Permissions
   - Location: Allow all the time
   - Storage, Phone: Allow
   - Battery optimization: Don't optimize

**Location Permission:** GNSS Master needs continuous location access to function. The "Allow all the time" option prevents Android from suspending location services when the app is in the background. Without this, the mock location stops working when you switch to SW Maps.

**Battery Optimization:** Android aggressively limits background apps to save battery. If GNSS Master is optimized, Android will suspend it after a few minutes, killing the GPS feed. Disabling optimization keeps it running continuously throughout your survey session.

### GNSS Master Configuration

**1) Install:** Download from Google Play Store

**2) Connection:** Menu → Receiver → USB

**3) Mock Location:** Menu → Mock Location → Enable

**4) Test:** Verify position appears in Google Maps

**USB Connection:** This tells GNSS Master to expect the receiver on the USB port rather than Bluetooth or internal GPS. The app will look for a USB serial device when you connect the rover.

**Testing:** Open Google Maps and watch the position. If it shows your external receiver location and updates smoothly, the integration works. If it shows your phone's GPS position or doesn't update, the mock location isn't working — check permissions and app configuration.

### USB Connection Setup

1. Connect USB OTG cable to Android
2. Connect to rover F9P USB port
3. Power rover, wait 30 seconds
4. GNSS Master should auto-detect device
5. Verify satellite tracking and RTK status

**USB OTG:** On-The-Go cables let Android devices act as USB hosts rather than only peripherals. Your phone can connect to the rover the same way a computer would. Not all USB cables support OTG — verify you have an OTG cable.

**Auto-Detection:** GNSS Master scans for USB serial devices when you select USB connection mode. If it doesn't find the rover, check cable connections, verify the rover is powered, and confirm USB debugging is enabled on the Android device.

---

## Appendix B: SW Maps Configuration

SW Maps provides field data collection with quality control features, attribute forms, and GIS export capabilities. Proper configuration prevents data quality problems and simplifies post-processing.

### Project Creation

**1) New Project:** `Site_Name_YYYY_MM_DD`

**2) Coordinate System:**
   - Determine your UTM zone EPSG code (see Section 1 instructions)
   - Search for your EPSG code (example: 32748 for UTM 48S)
   - Select: WGS 84 / UTM zone XX[N/S]
   - VERIFY: Correct EPSG code, units = metre

**Project Naming:** Include the date and site name in the project name. When you create multiple projects for the same site, dates prevent confusion about which data is which. This is critical during post-processing when you're working with files copied to a computer weeks after field collection.

**Coordinate System Selection:** The EPSG code is unambiguous — it specifies WGS84 datum, UTM projection, zone number, and hemisphere. Searching by EPSG code prevents selecting wrong zones or similar-sounding systems. Verify the description matches your zone and units show "metre" not "degree". Degrees indicate geographic coordinates, not projected coordinates — a critical mistake.

**Example for Sukabumi, Indonesia:**
- Search: 32748
- Select: WGS 84 / UTM zone 48S
- Verify: EPSG:32748, units = metre

### GPS Settings

- GPS Source: Device internal GPS
- Averaging Method: By Time
- Default times: 30s open sky with steady FIX; 60s canal or partial obstructions; 120s marginal conditions
- Precision thresholds: H=2cm/V=3cm (std), H=4cm/V=6cm (canal)

**Device Internal GPS:** This seems counterintuitive when you're using an external receiver, but GNSS Master feeds the external receiver data through the Android internal GPS interface via mock location. SW Maps reads the "internal GPS" and receives the high-accuracy external data.

**Averaging Method:** Time-based averaging collects positions for a specified duration and averages them. This reduces noise and provides more stable coordinates than single-epoch measurements. Distance-based averaging (collect until the point doesn't move more than X centimeters) works poorly with RTK because the positions are already very stable and the app might never trigger the save.

**Precision Thresholds:** SW Maps can enforce quality gates by refusing to save points that exceed precision thresholds. Set these to match your quality requirements — 2cm horizontal, 3cm vertical for standard environments. This prevents accidentally saving poor-quality points when you're not paying attention to the status display.

### Survey Layers

Create these feature layers in your SW Maps project (all POINT geometry). The right column shows the label you type into the point's **Remarks** field — this is what the post-processing script reads. See the full [Point Naming Convention](#point-naming-convention) in Section 1, including the `*` no-pole marker.

| Layer | Consumed by ORC script? | Remarks value |
|-------|-------------------------|---------------|
| **Ground Control Points** | Yes | `GCP1`, `GCP2`, ... |
| **Discharge Cross Section** | Yes | `XS1`, `XS2`, ... (LB → RB) |
| **Water Level** | Yes | `WL1`, `WL2`, ... |
| **Camera Location** | Yes (one point only) | `CAM` |
| **Check Point Location** | Spread report only (no CSV) | `CP_START`, `CP_NOON`, `CP_END` |
| **Level Cross Section** | No — field records only | free-form (e.g. `LXS1`, `LXS2`, ...) |
| **Camera FOV** | No — field records only | free-form |

Append a trailing `*` to any label (`GCP5*`, `CAM*`, etc.) if that specific point was measured without the pole. The script applies pole-length subtraction to every ORC-consumed point by default; the `*` is the only way to bypass it.

**Layer Organization:** Separate layers for different point types simplify processing and prevent mistakes. You can apply different symbology, filtering, and export rules to each layer. During post-processing, you load only the layers you need for each analysis step.

**Attribute Configuration:** Keep attributes minimal. The only attribute you fill in by hand is the point's **Remarks** field (per the naming convention above). SW Maps records measurement time, PDOP, satellite count, horizontal/vertical precision, and fix status on every saved point automatically — you do not need to define those as layer attributes.

---

## Appendix C: Base Station u-center Config

u-center is u-blox's configuration software for their GNSS receivers. You'll use it to configure the base station for survey-in mode, enable RTCM correction output, and start raw data logging for PPP processing.

### Connection Setup

1. Launch u-center, File → New
2. Receiver → Connection → Select COM port
3. Baud: 38400 or 115200, Connect

**COM Port Selection:** When you plug in the base station, Windows assigns it a COM port number. Device Manager (Windows) or terminal commands (Mac/Linux) show available ports. If multiple USB serial devices are connected, you might need to try each port to find the right one. u-center displays satellite data when connected successfully.

**Baud Rate:** This is the communication speed between computer and receiver. Most u-blox receivers support 38400 baud by default. Some run at 115200 for faster data transfer. Try the default first, then higher speeds if connection fails.

### Survey-In Configuration (TMODE3)

1. View → Configuration → UBX → CFG → TMODE3
2. Mode: Survey-in
3. Minimum time: 1800-3600 seconds (30-60 min)
4. Required accuracy: 0.25 meters
5. Send Configuration

**TMODE3:** This is u-blox's timing mode configuration message. It controls whether the receiver operates as a rover (normal mode), base station (survey-in or fixed mode), or timing reference. Survey-in mode tells the receiver to calculate its position through extended observation and then transmit corrections based on that position.

**Minimum Time:** The receiver must collect data for at least this duration before completing the survey-in. 1800 seconds (30 minutes) provides ~0.5m accuracy. 3600 seconds (60 minutes) improves to ~0.25m. The receiver might finish sooner if it achieves the required accuracy threshold quickly, but usually the time limit is the controlling factor.

**Required Accuracy:** This sets the position uncertainty threshold. The receiver monitors how much its calculated position varies. When the variation stays within this threshold for the specified duration, the survey-in completes. 0.25 meters is appropriate for RTK base stations — good enough for corrections while not requiring excessive observation time.

### RTCM3 Output (if not using a pre-configured base and rover)

1. UBX → CFG → PRT → UART2 → Protocol out: RTCM3
2. UBX → CFG → MSG → Enable RTCM messages:
   - 1005 (Station ARP): Rate 10
   - 1077 (GPS MSM7): Rate 1
   - 1087 (GLONASS MSM7): Rate 1
   - 1097 (Galileo MSM7): Rate 1

**RTCM3 Protocol:** Real-Time Correction Messages version 3 is the standard format for transmitting differential GNSS corrections from base to rover. The base sends messages describing its position, satellite observations, and calculated corrections. The rover receives these messages and applies them to its own observations.

**UART2:** This is a serial port on the receiver that can connect to a radio, cellular modem, or other communication device. By configuring UART2 to output RTCM3, the base automatically transmits corrections through whatever communication device you've connected.

**Message Types:** Message 1005 describes the base station position (the anchor reference point). GPS, GLONASS, and Galileo MSM7 messages contain full precision multi-signal carrier phase and pseudorange observations for each satellite system. The rover needs all these message types to achieve RTK FIX solution.

**Message Rates:** 1005 transmits every 10 seconds — the base position doesn't change, so infrequent updates are adequate. Observation messages (1077, 1087, 1097) transmit every second (Rate 1) to provide continuous corrections as satellites move and signals change.

### Raw Data Logging

1. UBX → CFG → MSG → Enable on USB:
   - UBX-RXM-RAWX: Rate 1
   - UBX-RXM-SFRBX: Rate 1
   - UBX-NAV-PVT: Rate 1
2. File → Database Logging → Start (UBX format)

**RXM-RAWX:** This message contains raw carrier phase and pseudorange measurements for each satellite. PPP processing needs these raw observations to calculate precise positions. Without RAWX, you only have processed positions, which aren't adequate for PPP.

**RXM-SFRBX:** Subframe buffer messages contain the navigation data broadcast by satellites — ephemeris (orbital parameters) and almanac (constellation status). PPP services need this data to determine satellite positions accurately.

**NAV-PVT:** Position Velocity Time messages contain the receiver's calculated position, velocity, and time. While not strictly necessary for PPP, these messages help verify the receiver is working correctly and provide context for the raw observations.

**UBX Format:** Save in u-blox binary format rather than NMEA text format. UBX contains more information and higher precision than NMEA. You'll convert UBX to RINEX later for PPP processing.

---

## Appendix D: Calibration Video and GCP Reference Photo

The calibration video is captured from the station's own camera in its final mounted position. Procedure for capturing it — camera-profile preflight, the `orc-calibration-capture` helper script, validation of the resulting MP4 and sidecar JSON — lives in **Phase 2 of `../spring_2026_ID/docs/VIDEO_CONFIG_SETUP.md`**. This appendix covers the field-side work that complements Phase 2.

### Before the Calibration Video

- Camera profile test complete and winning profile pushed to the camera (Phase 1 of `VIDEO_CONFIG_SETUP.md`).
- GCP markers placed in their final positions within the camera's field of view.
- Scene clear: no people, boats, vehicles, or waved markers during the capture.

**GCP Visibility:** Every GCP you intend to survey must be visible in the calibration video. If a marker is outside the camera's field of view or occluded by vegetation or terrain, it cannot be used for photogrammetric processing. Check visibility before you capture the video — moving a marker after the capture invalidates the video.

### GCP Reference Photo

In addition to the calibration video itself, take a **numbered reference photo** of the markers — either a separate still photo or a frame grab from the video, annotated with the GCP labels (`GCP1`, `GCP2`, ...) you will use during the GPS survey.

**Why:** in Phase 5 of `VIDEO_CONFIG_SETUP.md` you upload `gcps.csv` into the ORC-OS UI and click each GCP's pixel location in the video frame. The click order must match the CSV's label order. The reference photo is your lookup: which physical marker corresponds to `GCP1`? `GCP2`? The photo prevents mixing them up — a mismatch between clicked pixel location and labeled CSV row produces a garbage pose fit with no obvious error, only a bad RMS reprojection number down the line.

Print the photo or keep it open on the field laptop while you author the video configuration in Phase 5.

---

## Appendix E: Troubleshooting

### No RTK FIX

- Check correction source: base survey-in completed and RTCM corrections flowing over the radio link
- Verify correction stream: correction age should be <5 seconds
- Wait longer (up to 20 minutes for initial convergence)
- Move to better sky view

**Survey-In Completion:** The base must finish its survey-in process before transmitting corrections. Check the base station display or u-center to confirm TMODE3 shows "Survey-in completed" or "Fixed" status. If the survey-in is still running, you'll receive corrections but they're based on an incomplete position calculation.

**Radio Link:** Verify the rover receives corrections. Most rover receivers display correction age and source. If correction age exceeds 60 seconds, the link is broken or intermittent. Check radio power, antenna connections, and distance between base and rover. Radio range varies with terrain, vegetation, and frequency — typical range is 1-5 km for low-power radios, 10-30 km for higher-power systems.

**Initialization Time:** RTK solutions require resolving integer ambiguities in the carrier phase measurements. This process can take seconds in ideal conditions or minutes in challenging conditions. Be patient. If FIX doesn't occur within 20 minutes, something is wrong — poor satellite geometry, weak signal quality, incorrect configuration, or excessive baseline distance.

**Sky View:** Trees, buildings, and terrain block satellites and cause multipath. Move to a location with open sky down to 15° above all horizons. Even partial obstructions can prevent FIX solution.

### Poor Precision

- Check satellite count, PDOP
- Move away from reflective surfaces
- Use bipod for stability
- Extend averaging time

**Satellite Count:** Fewer than 8 satellites provides weak geometry. Enable all constellations (GPS + GLONASS + Galileo + BeiDou) to maximize satellite visibility. Check receiver configuration to confirm multi-constellation mode is active.

**Reflective Surfaces:** Water, metal roofs, vehicles, and smooth ground can reflect signals. The receiver sees both the direct signal and the delayed reflected signal, confusing the position calculation. Move 5-10 meters away from reflective surfaces.

**Pole Stability:** Hand-holding a 2m pole introduces centimeter-level position variations from hand shake and wind. A bipod or fixed mount eliminates these variations. If you must hand-hold, brace the pole against your body and take shallow breaths during measurement.

**Averaging Time:** In marginal conditions — borderline PDOP, fewer satellites, known multipath — step up from 30s to 60s, and up to 120s if conditions are genuinely poor. Extra averaging reduces random noise and buys protection against a flaky FIX, but it cannot fix systematic problems (multipath, poor PDOP).

### USB Connection Issues

- Check USB OTG cable
- Power cycle rover and Android
- Verify USB debugging enabled
- Try different USB port

**Cable Quality:** USB cables have four wires — power, ground, and two data lines. Cheap cables sometimes omit the data lines (they only charge devices). Verify your cable supports data transfer by testing it with file transfer between devices.

**Power Cycling:** Connection issues often resolve with a complete power cycle. Turn off the rover, disconnect USB, close GNSS Master, wait 30 seconds, then reconnect and restart in sequence: rover power on, wait 30 seconds, connect USB, launch GNSS Master.

**USB Debugging:** Android blocks USB communication unless debugging is enabled. Check Settings → Developer Options → USB Debugging. If this keeps disabling itself, check for security software that restricts debugging.

**Port Selection:** Some Android devices have multiple USB modes (charging only, file transfer, MIDI, etc.). When you connect the rover, a notification appears asking which mode to use. Select "File transfer" or "USB tethering" mode to enable full communication.

### Base Station Problems

- Check power, antenna connections
- Verify survey-in status in u-center
- Monitor RTCM output
- Restart if necessary

**Power Issues:** Verify the base station is receiving power — LEDs should be illuminated or flashing. Check battery voltage if using battery power. F9P receivers draw ~1W typically, more during initialization. A depleted battery might power the receiver but not at full capability.

**Antenna Connection:** Ensure the antenna cable is firmly connected at both ends. A loose connection degrades signal quality dramatically — the receiver might still track satellites but with poor signal strength and high noise.

**Survey-In Status:** Connect u-center to the base and check View → Messages View → NAV → SVIN (Survey-In). This shows the current survey-in status: duration elapsed, position variation, and whether survey-in completed. If variation isn't converging, satellite geometry is poor — wait longer or restart at a different time of day.

**RTCM Output:** Use u-center's Messages View to monitor RTCM messages on UART2. You should see 1005 messages every 10 seconds and 1077/1087/1097 messages every second. If messages aren't transmitting, check the PRT and MSG configuration.

---

## Appendix F: AUSPOS Submission

AUSPOS is the recommended processing service for Indonesia and Asia-Pacific surveys. It uses network-based processing with APREF regional reference stations.

### Submission Process

1. **Navigate to AUSPOS:** https://www.ga.gov.au/auspos

2. **Prepare your RINEX file:**
   - Convert UBX to RINEX using CONVBIN (see Step 1)
   - Locate the .obs file (RINEX observation data)
   - File should be 6-12 hours of base station observations

3. **Upload and Configure:**
   - Click "Choose File" and select your .obs file
   - Enter your email address (results sent here)
   - **Antenna Type:** Select from dropdown:
     - TRM29659.00 (recommended for ArduSimple multiband)
     - SEPCHOKE_MC (Septentrio multiband alternative)
     - "Unknown" if no good match available
   - **Antenna Height:** Enter height in meters (ground mark to antenna ARP)
   - **Processing Mode:** Static (default)

4. **Submit:**
   - Review information for accuracy
   - Click "Submit" button
   - Save confirmation number for tracking

5. **Receive Results:**
   - Typical processing time: 1-4 hours
   - Email notification when complete
   - Download results report (PDF with coordinates)

### Understanding AUSPOS Results

**Results Format:**
- Coordinates in WGS84 geographic (latitude, longitude, height)
- Quality indicators (RMS, standard deviations)
- Processing details (reference stations used, observation statistics)

**Extract Coordinates:**
- Note latitude, longitude, ellipsoidal height
- Convert to UTM using coordinate converter or QGIS
- Use these as your corrected base coordinates
- Calculate translation from survey-in coordinates

**Quality Indicators:**
- Horizontal RMS <5cm: Excellent
- Horizontal RMS 5-10cm: Good
- Horizontal RMS >10cm: Review for issues (short session, poor satellite geometry)

---

## Appendix G: CSRS-PPP Submission

CSRS-PPP provides true PPP with Ambiguity Resolution (PPP-AR), offering fastest convergence and multi-GNSS processing. Best for shorter sessions or when AUSPOS unavailable.

### Submission Process

1. **Navigate to CSRS-PPP:** https://webapp.csrs-scrs.nrcan-rncan.gc.ca/geod/tools-outils/ppp.php

2. **Prepare your RINEX file:**
   - Same .obs file used for AUSPOS
   - Can also submit compressed (.zip, .gz)
   - Multi-GNSS data (GPS+GLONASS+Galileo) will be processed

3. **Upload and Configure:**
   - Click "Browse" to select RINEX file
   - Enter email address
   - **Processing Mode:** Static
   - **Product Type:** Select based on needs:
     - **Final products:** Best accuracy (12-48 hour delay), recommended for most surveys
     - **Rapid products:** Good accuracy (2-8 hour delay), faster turnaround
     - **Ultra-rapid products:** Quick results (30 min delay), GPS+GLONASS only
   - **Antenna Type:** Select from list or use "Unknown"
   - **Antenna Height:** Enter in meters
   - **PPP-AR:** Enabled by default (recommended for Galileo data after Nov 2022)

4. **Advanced Options (Optional):**
   - Coordinate system: WGS84 (default), NAD83, ITRF
   - Can select specific output formats

5. **Submit:**
   - Review settings
   - Click "Submit" button
   - Note job ID for tracking

6. **Receive Results:**
   - Processing time: 2-8 hours (rapid), up to 48 hours (final)
   - Email with download link
   - Multiple format options (PDF, TXT, XML)

### Understanding CSRS-PPP Results

**Results Format:**
- Coordinates in selected reference frame (WGS84, NAD83, or ITRF)
- Quality estimates (formal errors, RMS)
- Ambiguity resolution status (fixed/float for each epoch)
- Multi-GNSS processing statistics

**PPP-AR Advantage:**
- Ambiguity resolution achieves sub-centimeter accuracy faster
- Look for "Fixed" ambiguity status in results
- Fixed ambiguities = better accuracy than float solution

**Multi-GNSS Benefit:**
- Results show which constellations were processed
- GPS+GLONASS+Galileo typically achieves 30-40% faster convergence
- More satellites = better geometry = better accuracy

---

## Appendix H: GAPS Submission

GAPS provides true PPP with well-documented algorithms, ideal for cross-validation and academic applications.

### Submission Process

1. **Navigate to GAPS:** https://gaps.gge.unb.ca

2. **Create Account (Optional but Recommended):**
   - Free registration
   - Allows tracking multiple submissions
   - Saves antenna preferences

3. **Prepare your RINEX file:**
   - Same .obs file used for other services
   - Accepts RINEX 2.x or 3.x
   - Multi-GNSS supported

4. **Upload and Configure:**
   - Select "Submit Data" from main menu
   - Upload .obs file
   - Enter email address
   - **Processing Mode:**
     - Static (for base station surveys)
     - Kinematic (for moving surveys - advanced)
   - **Antenna:**
     - Search database for your antenna model
     - Or enter "Generic" for unknown models
   - **Antenna Height:** Enter in meters
   - **GNSS Constellation Selection:**
     - GPS only
     - GPS + GLONASS
     - GPS + GLONASS + Galileo (recommended)

5. **Advanced Options:**
   - Elevation mask (default 10°)
   - Tropospheric modeling options
   - Ionospheric correction methods
   - Can leave defaults for standard processing

6. **Submit:**
   - Review parameters
   - Click "Process" button
   - Save submission confirmation

7. **Receive Results:**
   - Processing time: 2-6 hours typical
   - Email notification with results
   - Can also log in to view processing status

### Understanding GAPS Results

**Results Format:**
- Coordinates in ITRF (International Terrestrial Reference Frame)
- Can be transformed to WGS84 (nearly identical for most purposes)
- Position time series (shows convergence over session)
- Quality statistics and residuals

**Algorithm Transparency:**
- GAPS provides detailed processing reports
- Shows which satellites were used
- Explains which corrections were applied
- Good for understanding PPP methodology

**Cross-Validation:**
- Compare GAPS results with AUSPOS results
- Differences should be <2-3cm if both processed correctly
- Large differences (>5cm) indicate potential issues to investigate

---

## Appendix I: Survey Equipment Rental in Jakarta

If you don't have your own RTK GNSS equipment, several companies in the Jakarta area rent survey-grade instruments. WhatsApp is the primary communication channel for most of these companies — initiate contact there rather than email.

### Jakarta-Based Companies

| Company | Phone / WhatsApp | Email | Location | Equipment |
|---------|-----------------|-------|----------|-----------|
| **Indosurta Group** | 021-5315-8019 / [mobile number removed] | info@indosurta.co.id | BSD City, Tangerang Selatan | GPS RTK, total station |
| **Dinar Geoinstrument** | [mobile number removed] / [mobile number removed] | marketing@dinargeo.co.id | Pondok Kelapa, Jakarta Timur | GPS RTK, total station, theodolite |
| **CV. AMS** | [mobile number removed] (Susep) | admin@akurasimisisurvey.co.id | Jl. Salman 103, Kebon Jeruk, Jakarta Barat | GPS RTK, total station, theodolite |
| **Trans Survey** | 021-22544580 / [mobile number removed] | transsurvey1@gmail.com | Jl. Joglo Raya 27A, Jakarta Barat | GPS RTK, total station |
| **Sewatotalstation.com** | [mobile number removed] (Indra) / [mobile number removed] | indonesiasurvey@yahoo.com | Petukangan Utara, Jakarta Selatan | GPS RTK, total station (**Leica brand stocked**) |
| **PT Duta Basis Dataprima** | 021-22703696 | dutabasis@dutabasis.com | Jl. RC Veteran Raya 1, Bintaro, Jakarta Selatan | Leica 3D scanners, high-end survey equipment |
| **Duta Survey (Jakarta branch)** | 021-26964517 / [mobile number removed] | alatsurveytopcon@yahoo.com | Jl. Al-Fajri 14AH, Pasar Minggu, Jakarta Selatan | GPS RTK, total station |

### Companies Serving Jakarta from Nearby Cities

| Company | Phone / WhatsApp | Email | Base | Equipment |
|---------|-----------------|-------|------|-----------|
| **CV BNT** | 022-87521608 / [mobile number removed] | bnt.bdg@gmail.com | Bandung (ships to Jakarta) | GPS RTK, total station, drone |
| **CV ADHIJASA** | [mobile number removed] | Visit adhijasa.com | Bandung (delivers to Jakarta) | GPS RTK (Hi-Target, Trimble, Sokkia) |
| **DND Survey** | 022-5442-0354 / [mobile number removed] | dndsurvey90@gmail.com | Bandung (delivers to Jakarta) | GPS RTK, total station |
| **MSDI** | Via msdi.co.id/contact-us | (website form) | Bali HQ (serves nationally) | Emlid RS2, Trimble R8S, drone LiDAR |

### Approximate Daily Rental Rates (2025-2026)

| Equipment | IDR/day | USD/day |
|-----------|---------|---------|
| GNSS RTK rover (entry-level) | 500,000 - 750,000 | $30 - 46 |
| GNSS RTK rover (mid-range, e.g. Emlid RS2) | 1,000,000 - 1,700,000 | $61 - 105 |
| GNSS RTK rover (high-end, e.g. Trimble/Leica) | 1,500,000 - 2,000,000+ | $92 - 125+ |
| Total station (reflectorless) | 600,000 - 1,200,000 | $37 - 74 |

Weekly rates are typically 5-6x the daily rate. Most vendors require a 50% deposit.

### Notes

- **English-speaking service:** MSDI (msdi.co.id) and PT Duta Basis Dataprima (dutabasis.com) have the most professional English-language websites. Indosurta has partial English content.
- **Rental process:** Most transactions start via WhatsApp message. Expect to provide ID and a deposit. Larger companies (Indosurta, Duta Basis) provide formal rental agreements.
- **Delivery:** Many companies will deliver equipment to your project site within Jabodetabek (Jakarta, Bogor, Depok, Tangerang, Bekasi).

### Websites

- Indosurta rental page: https://indosurta.co.id/layanan/rental-sewa/
- CV BNT rental page: https://totalstation.co.id/product/rental-total-station-dan-gps-rtk-geodetik/
- MSDI rental page: https://www.msdi.co.id/services/rental-gnss-survey-instrument/
- DND Survey rental page: https://dndsurvey.id/rental-sewa-alatsurvey/
- Dinar Geoinstrument rental page: https://dinargeo.co.id/rental-sewa-alat-survey/
- CV AMS rental page: https://akurasimisisurvey.co.id/sewa-alat-survey/

---

**Document Version:** 2026-04-19
**Author:** Tom Jordan / OpenRiverCam Project
**Purpose:** Field procedure documentation — local base station + PPP workflow
**Companion document:** `SURVEY_PROCESS_v3_ntrip.md` (NTRIP workflow, for sites with cell coverage)
**Supersedes:** `SURVEY_PROCESS_v3.md` (combined NTRIP + base station document)
