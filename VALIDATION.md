# Validation record

## 0.3.0 • Read-only review of an existing modular arm

The review matched the seven printable meshes to the source geometry and used the current connectors in place of superseded keys in an older assembly. Temporary SolidCraft MCP checks found no rigid interference in the long and short nominal configurations. With the sleeves and pins fixed relative to each upstream member, simultaneous rotations of 0.5 degrees at both joints in either direction were clear. One degree per joint in the tested positive direction produced four intersections. These are sampled poses, not measured backlash or a prediction of elastic deflection.

The first insertion of a split latch had only 0.02 mm of nominal total clearance after squeezing. A four-plate slice also showed support paths entering the two latch guides. A single physical mating pair would be needed to verify assembly and release. A separate rod fit check distinguished a narrow entry throat from actual axial retention. No private model files are included.

## 0.2.0 • Initial regression exercises

### Repeatable software checks

From the repository root run `python -B -m unittest discover -s tests -v`. The suite covers fit calculations, file isolation, incomplete reports, malformed flags, per-layer toolpaths, an interrupted modifier boundary and package links. Tests use synthetic inputs. They require neither a printer nor private design files.

### Integration exercises

These were separate development runs with private inputs. The repository excludes personal models, photos and printer profiles.

- **Four-plate project.** Bambu Studio 02.07.01.62 sliced all four plates. Support was generated only on plate 4. All four plates had the XML warning `bed_temperature_too_high_than_filament` (1000C001) absent from the JSON warning fields. The reporting tool returned 1 for review. The experiment preserved the source profile.
- **Structural continuity.** Same extension, orientation, seven base walls and local density overrides. On a disposable copy we also changed the wall count to four inside two modifiers. Both variants had outer-wall crossings at both shoulders on 100/100 layers. At the two modifier boundaries the density-only version had crossings on 100/100 layers and the changed-wall version on 0/100. A negative probe in empty space found no crossings. The density-only version was estimated at 38.07 g and 5312 s, the other at 37.27 g and about 5900 s. This detects a path discontinuity. It does not measure breaking force or prove the cause of an earlier fracture.
- **Captive square button.** SolidCraft MCP dry runs tested a 10.4 mm square opening. A 10 mm stem shifted 0.3 mm interfered by 0.1 mm on one side. A 12 mm retaining flange at 1 mm attempted penetration blocked axial extraction with 35.84 cubic mm overlap. A separate agent found that a 9.6 mm stem and 12 mm flange in a 13 mm guide cleared at 0.3 mm shift but interfered at 2 degrees of simultaneous rotation. Reducing the sizes to 9.4 and 11.8 mm resolved that specific pose at the cost of more play. Those dimensions are a sensitivity test, not a recommended fit.
- **Independent review.** Revisited a clip rotating about its engaged edge, a disappearing engraving, and an ambiguous offset versus unwanted play. The guides now distinguish these cases and describe counter-tests.

## Open physical questions

No print, fatigue, load-rating or support-fin test was performed for this release. Toolpath continuity is necessary in some joints but insufficient to predict strength. Verify actual motion, retention, surface finish, creep and service loads on representative samples. The written engraving workflow still needs a native editor round-trip for each target slicer.
