# Site survey for a river camera station

This folder holds the survey procedures, tools and notes from our work at
Sukabumi, Indonesia, in 2026. It starts with what a survey is for and what we had
to do to get a usable one. The file guide is further down.

If you are deciding whether to build a station, you need only the first three
sections. Technical staff and survey partners can go on to the file guide.

## Why a station needs a survey

A camera sees pixels. To say how fast the water moves in meters per second, the
software must know how many meters one pixel covers at the river, and how deep and
wide the water is. The survey supplies this. It is not an extra: the flow numbers
a station produces are only as good as the survey behind them.

A survey for one station produces four things:

| Product | What it is | What it is used for |
|---|---|---|
| **Ground control points** | Markers placed on the banks and walls in view of the camera, each with a measured position (east, north, height) | Calibrating the camera view, so that the software knows where the camera is and where it points |
| **Cross-section** | The shape of the river bed along a line across the channel, from one bank to the other | Turning surface velocity into discharge |
| **Water level reference** | The height of the water surface on the day of the survey, tied to the same heights as the markers | Knowing the water level at any later time |
| **Check points** | Surveyed points that are measured like the markers but kept out of the calibration | Testing how accurate the survey is |

<p>
  <img src="../spring_2026_ID/docs/figures/explainer_survey_products.svg" alt="A river reach seen from above, with a camera on one bank, ground control markers and check points on both banks, a cross-section line across the river and a water level reference" width="100%">
</p>

All four must be in the same coordinate system, and they must be accurate to a few
centimeters. At our site the river was about 3 m wide and up to about 60 cm deep
when we surveyed it, so an error of tens of centimeters is large compared with the
river itself.

## What we had to do at Sukabumi

1. **First attempt: GNSS (RTK) survey by our own team, April 2026.** RTK uses
   satellite receivers and a correction signal to reach centimeter accuracy. We
   used a rover and a temporary base station. The check points disagreed by about
   99 cm horizontally and 139 cm vertically, against a target of 3 cm and 4 cm.
2. **Second attempt, the next day, with the same equipment.** The check points
   showed the same level of disagreement. We have not identified the cause. The
   candidates are an urban site with buildings close to both banks, the quality of
   the base station position, reflected signals and a partly blocked sky.
3. **A calibration from the data we had.** We wrote software to search for the
   subset of markers that agreed with each other and to fit the camera to them.
   Six markers gave a fit error of 4.6 cm. This let the station start producing
   output, but the measurements still carried the survey's error. We treated them
   as showing that the station worked, and not as measured discharge.
4. **A total station survey by IPB.** A total station measures angles and
   distances from a fixed point to a prism, and does not depend on satellite
   signals. IPB surveyed the markers and the cross-section this way. We calibrated
   the camera from their data alone. This calibration was applied on 11 June 2026
   and the station still runs on it. Its fit error (RMSE) is 3.7 cm, against our
   target of 5 cm.

<p>
  <img src="../spring_2026_ID/docs/figures/explainer_survey_story.svg" alt="Timeline: two GNSS surveys in April disagreed by about 99 cm and 139 cm against a target of 3 and 4 cm; an interim calibration from six markers had a fit error of 4.6 cm; the IPB total station survey, applied 11 June, gave a fit error of 3.7 cm" width="100%">
</p>

The fit error describes how well the camera model matches the surveyed markers.
It is not the accuracy of the discharge, which has not been checked against an
independent measurement.

## What we recommend

- **Plan the survey as skilled work, and budget for it.** We estimate Rp 5 to 15
  million per site (about USD 300 to 950) if it is contracted. See R2 in the
  [recommendations](../spring_2026_ID/docs/RECOMMENDATIONS.md).
- **If a survey method fails once at a site, change the method.** Repeating it with
  the same equipment gave us the same result. See R19.
- **Include an independent check in the plan.** Measure some points a second way,
  for example a tape measurement between two markers, so that a problem appears
  while the team is still at the site.
- **Involve a local university or survey partner early**, in choosing the site and
  the method (R18).

We cannot say whether RTK would work at another site. Our experience is one urban
canal. The RTK procedures are kept here for sites where conditions are different.

## File guide

### Procedures

| File | Status |
|---|---|
| [`outsourced_survey_brief.md`](outsourced_survey_brief.md) | **Start here for a new site.** The scope of work for a contracted survey: deliverables, checks and options for providers. Written for RTK. The deliverables apply to any method. |
| [`Sukabumi_survey_salvage_methodology.md`](Sukabumi_survey_salvage_methodology.md) | A plain-language account of how we calibrated the camera from the first, noisy survey. |
| [`SURVEY_PROCESS_v3_ntrip.md`](SURVEY_PROCESS_v3_ntrip.md) | RTK procedure using a national correction network (InaCORS in Indonesia). Not used at Sukabumi. |
| [`SURVEY_PROCESS_v3_base.md`](SURVEY_PROCESS_v3_base.md) | RTK procedure using our own base station. Used twice at Sukabumi with the results above. |
| [`SURVEY_PROCESS_v2.md`](SURVEY_PROCESS_v2.md) | Earlier version of the RTK procedure. Kept for reference. |
| [`InaCORS_HOWTO.md`](InaCORS_HOWTO.md), [`PPP_TRANSLATION.md`](PPP_TRANSLATION.md), [`QUICK_NOTES.md`](QUICK_NOTES.md), [`QGIS_Reproject_WGS84_to_UTM48S.md`](QGIS_Reproject_WGS84_to_UTM48S.md), [`SURVEY_DATA_PROCESSING.md`](SURVEY_DATA_PROCESSING.md) | Supporting notes for the RTK procedures: network registration, coordinate correction, map projection and processing in QGIS. |

### Tools

These were written for the Sukabumi survey. They are examples, and they are not
supported software for other sites. They are written in Python, and some need
the pyorc library.

| File | What it does |
|---|---|
| [`orc_ingest_ipb_xlsx.py`](orc_ingest_ipb_xlsx.py) | Converts the IPB total station workbook into the format ORC-OS reads |
| [`orc_survey_prep.py`](orc_survey_prep.py), [`orc_survey_prep.md`](orc_survey_prep.md) | Converts a field GeoJSON export into the files ORC-OS needs for a video configuration |
| [`orc_build_camera_config.py`](orc_build_camera_config.py) | Builds the camera calibration from a video frame and the surveyed markers |
| [`ipb_gcp_click.py`](ipb_gcp_click.py) | Helps an operator click the markers on a video frame, with a predicted overlay |
| [`orc_auto_fit.py`](orc_auto_fit.py), [`auto_fit/`](auto_fit/), [`AUTO_FIT_DESIGN.md`](AUTO_FIT_DESIGN.md), [`AUTO_FIT_USAGE.md`](AUTO_FIT_USAGE.md), [`ORC_FIT_STRATEGY.md`](ORC_FIT_STRATEGY.md) | The search for the markers that agree, used for the first calibration |
| [`orc_xs_from_depths.py`](orc_xs_from_depths.py), [`orc_reverse_xs.py`](orc_reverse_xs.py), [`orc_apply_pole_lengths.py`](orc_apply_pole_lengths.py), [`orc_rename_points.py`](orc_rename_points.py), [`orc_geojson_to_kml.py`](orc_geojson_to_kml.py) | Small helpers for cross-section depths, point order, pole lengths, point names and viewing a survey in Google Earth |
| [`calibration/`](calibration/) | A printable board for calibrating the camera lens |
| [`tests/`](tests/) | Tests for the fitting tools |

### Research

[`research/`](research/) has our notes on the correction network, a laser
rangefinder and finding a professional surveyor.

## Related

- [Recommendations](../spring_2026_ID/docs/RECOMMENDATIONS.md), R2 and R19
- [Trip retrospective](../spring_2026_ID/LESSONS_LEARNED.md), section 7
- [Glossary](../GLOSSARY.md) for ground control point, total station, RMSE and
  related terms
- [Video configuration guide](../spring_2026_ID/docs/VIDEO_CONFIG_SETUP.md), where
  the survey files are used
