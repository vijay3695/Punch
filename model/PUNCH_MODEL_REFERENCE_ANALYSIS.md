# Punch-kun — 3D Model Reference Analysis

Status: initial photographic review complete; video review pending.
Source: `references/` on the repository's `main` branch.
Purpose: build a recognizable, anatomically grounded baby Japanese macaque character. This is a reference brief, not a completed 3D asset.

## Photographs reviewed

### 1. `2131387761747980408.jpg`
Full seated frontal view. Useful for the overall infant silhouette, rounded head, large forward-facing amber-brown eyes, dark crown/cheek fur, pale cream chest and belly, folded arms, tucked legs, and compact seated posture. The face has a pink central muzzle and eye surrounds.

### 2. `FB_IMG_1797041665643.jpg`
Standing/leaning full-body view. Useful for limb length and proportions, long arms relative to the torso, hand placement, feet, and the way the coat changes from darker head/back to lighter underside. The pose is dynamic, so use it as a pose reference rather than a neutral proportion plate.

### 3. `FB_IMG_1797101034357.jpg`
Tight facial and hands close-up. Important for eyelid folds, eye shape and iris color, pink skin around the eyes and muzzle, nose shape, fine muzzle texture, individual pale hairs around the face, and curled fingers near the mouth. This should guide facial sculpting and close-up materials.

### 4. `FB_IMG_1797129184318.jpg`
Side/rear three-quarter troop photograph. Useful for side head profile, ear placement, shoulder and back mass, coat direction, and natural seated body language. Subject identity in this group image should not be inferred solely from this photograph.

### 5. `HAW8BhgacAQnuBz.jpg`
Punch beside and holding the orange orangutan plush. This is the key accessory reference: rusty orange shaggy body, lighter beige face and extremities, large dark eyes, and soft oversized plush proportions. Model the plush as a separate asset with its own fur/material setup and attachment points so Punch can hold, hug, carry, or sleep beside it.

### 6. `HAYP1XHbYAAc1Ee.jpg`
Punch seated close against the orangutan plush. Useful for relative scale, plush silhouette, face placement, long soft limbs, and a natural cuddling pose. Also useful for the character's seated proportions.

### 7. `HZQGAXVX0AAaTKI.jpg`
Sleeping/resting macaque with another young macaque nearby. Useful for curled sleeping posture, closed eyelids, relaxed hands, belly/underside fur, and body compression while resting. Do not use the other macaque as a Punch identity reference.

### 8. `HZZKevZXAAADfA3.jpg`
Close side-profile portrait. Strong reference for the forehead-to-muzzle silhouette, eye socket, ear shape, pink nose/muzzle, cheek fur transition, and individual whiskery guard hairs. Use this alongside the frontal close-up to avoid a generic monkey face.

### 9. `IMG_20261213_074338_638.jpeg`
Full-body reclined/front view with arms extended. Useful for chest and belly fur distribution, shoulder width, arm length, hands, feet, inner-thigh skin/fur boundaries, and the pale underside. This is a valuable anatomy reference.

## Initial visual specification

- Species/style: realistic infant Japanese macaque; not a cartoon, humanized mascot, or generic adult macaque.
- Silhouette: oversized rounded infant head, compact torso, soft rounded belly, short sturdy legs, relatively long arms, small ears, and a visible macaque tail where supported by additional views.
- Face: pink skin around eyes and muzzle; broad, expressive amber-brown eyes; anatomically shaped eyelids; small nose and muzzle; subtle skin folds and fine facial texture.
- Coat: dense dark brown to charcoal-brown crown and facial framing; warmer brown/grey-brown back and limbs; distinctly pale cream/ivory chest and belly. Preserve the irregular natural transition rather than drawing a hard color boundary.
- Fur: layered direction-aware grooming. Shorter fine fur on face and hands; denser soft coat on crown, cheeks, shoulders, back and limbs; longer wispy guard hairs around silhouette. Fur should read as individual strands in close-ups, not a flat noise texture.
- Hands/feet: separate articulated digits, visible nails and skin creases; preserve the small infant scale and natural curled poses.
- Plush: separate orangutan plush asset, orange/rust shag pile, beige face/hands/feet, oversized soft body and limbs; do not merge it into Punch's mesh.

## Modeling and validation plan

1. Build the neutral anatomical base mesh from the full-body views; establish front, side and three-quarter proportions before detailed fur.
2. Sculpt the face using the frontal and side close-ups together; validate eye spacing, eyelid volume, muzzle projection, nose and ear placement.
3. Create separate skin and fur material regions with natural color transitions.
4. Add groomed fur for the high-detail master. Keep the master quality intact; create optimized runtime/LOD variants later rather than reducing the source sculpt.
5. Build the plush separately and check its scale against the two cuddling references.
6. Rig body, hands, feet, face and tail; validate seated, standing, reaching, cuddling and sleeping poses.
7. Compare turntable renders against the reference photos before requesting approval.

## Limits / items still to verify

- The two MP4 files have not yet been visually reviewed, so no movement or behavior claims are drawn from them.
- These photographs do not provide a clean orthographic turnaround. Some anatomy, especially the tail and hidden-side proportions, will need careful reconstruction and later validation.
- Group photographs are used only for broad macaque context unless Punch's identity is unambiguous in the frame.
- No 3D model, GLB, Blender file, rig, or animation has been created yet.
