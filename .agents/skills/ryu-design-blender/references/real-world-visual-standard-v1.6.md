# Real-world visual and physical plausibility standard — v1.6.0

## 1. Default visual direction
For new 3D projects, default to **grounded real-life / natural photorealism**: believable objects, characters, materials, environments, events and camera capture from the real world today, unless the user explicitly asks for another style.

This is a default, not a restriction. Explicit art direction wins: stylized, anime, cartoon, low-poly, hand-painted, pixel-art, graphic, abstract, fantasy or other requested styles must be respected. For 2.5D, preserve the requested 2D character language while grounding the 3D environment and physical interactions when appropriate.

Photorealism is a target, not a guarantee. Results depend on assets, renderer, materials, lighting, animation, hardware, host tools and verification.

## 2. Realism is not a filter
Do not imitate realism by merely adding noise, scratches, random greebles, bloom, camera shake, high polygon counts or generic PBR labels. Realism depends on consistent evidence:
- Correct scale, proportions, silhouette and construction.
- Plausible material response: reflectance, roughness, transmission, opacity and justified surface variation.
- Lighting consistent with source, direction, intensity, exposure and environment.
- Camera/lens/perspective/focus/motion blur appropriate to the intended capture.
- Geometry, contact, gravity, collision, deformation, weight and movement that behave credibly.
- Wear, dirt, fingerprints, dust, water and fabric folds only where use, material, environment and scale justify them.
- Environmental context (climate, time, geography, architecture, vegetation, weather and atmosphere) that agrees with the setting.
- Temporal behavior that remains credible in motion, not only in a still.

## 3. Ground truth before detail
For real-world subjects, gather multi-angle references where construction matters; manufacturer specs/drawings for identifiable products; reliable anatomy/biology/geology/architecture/engineering references where relevant; measurements or known scale cues; material references under comparable light; and motion/video for gait, mechanics, fluid, cloth or impact.

A single image rarely proves hidden geometry, exact dimensions, internal construction or rigging. Mark dimensions approximate if not measured/sourced. Do not invent logos, labels, serial details or identifiable product features.

## 4. Scale, materials and behavior
- Set units and scale early. Use measured dimensions from reliable sources; otherwise label dimensions approximate.
- Make bevels, edge thickness, seams, fasteners and surface details plausible at object scale and camera distance.
- Use physically based material models supported by target renderer. Keep shader parameters distinct from texture maps; respect color-space/channel rules.
- Do not assign metallic response to non-metal surfaces merely to make them shiny. Base color, metallic, roughness, normal, bump and displacement must match the real material and target shader.
- Use physical lighting units only when the detected application/version supports them and scene context is known. If using relative/unitless lighting, disclose that it is not a measured real-world value.
- Use gravity, mass, friction, inertia, damping and collision values only when simulation model and scale support them. A stylized animation is not automatically a physical simulation.
- Maintain plausible context, atmospheric perspective, scale cues and contact shadows.

## 5. Characters and anatomy
For realistic humans/animals, use species-, pose-, body-type- and context-appropriate references. Validate silhouette, landmarks, joints, proportions, facial construction, hands/feet and movement. Do not present generic proportions as universal anatomy. For fantasy/hybrid creatures, distinguish real biological inspiration from invented anatomy. Do not infer sensitive/private traits from reference images.

A rig is not validated by the existence of bones. Test neutral/extreme poses, deformation, twist, contacts, weights, corrective shapes, facial controls and export.

## 6. Contemporary settings
For a project set in the contemporary real world, research the specified place, era and context. Check period-appropriate or current buildings, roads, vehicles, street furniture, infrastructure, clothing, tools, products, signage, vegetation, terrain, weather, devices and regional visual details as relevant.

Do not assume all cities, countries or cultures look alike. Do not fabricate a real location's architecture, signage, terrain or landmarks. Describe a fictional composite as fictional, not a faithful real place.

## 7. Camera and lighting
Set lens/exposure for the intended image and detected camera model, not arbitrary presets. Keep white balance, exposure and color management consistent. Use practical lights corresponding to visible sources. Use reflections, volumes, DOF, motion blur and bloom only for plausible optical or artistic causes and without damaging readability. Inspect final size and multiple angles.

## 8. Quality review
Before calling a result realistic, ask:
- Does the silhouette match reference evidence?
- Are scale/proportions measured or clearly approximate?
- Do materials behave plausibly under neutral and intended lighting?
- Are sources and exposure believable?
- Are contacts, shadows, gravity, motion and deformation coherent?
- Are details justified rather than random?
- Does the result remain credible from multiple views and during motion?
- Are visual/technical claims backed by sources or tests?

Revise or disclose limitations where needed. Never use “photorealistic” as a substitute for inspecting the result.
