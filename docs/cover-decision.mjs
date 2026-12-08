// Cover decision for Halal Blur XR modes.
//
// est is null (no estimate yet / stale / model failed) or
// { age: number, gender: "male"|"female", genderProbability: 0..1 }
// from the on-device age/gender model. Estimates are guesses, so the
// rule is fail-safe: only a CONFIDENT opposite-gender adult, or a
// confident under-10 child, is left uncovered. Everything uncertain
// stays covered.
export function decideCover(mode, est) {
  if (mode === "all") return true;
  if (!est || !Number.isFinite(est.age) || !Number.isFinite(est.genderProbability)) return true;
  // Confident child: user rule is do not blur under-10s. Age models err
  // by years, so only skip well under 10; the 8-13 band is uncertain
  // and stays covered (fail-safe).
  if (est.age <= 8) return false;
  if (est.age < 13) return true;
  const p = Math.min(1, Math.max(0, est.genderProbability));
  const targetProb = (est.gender === "female") === (mode === "girls") ? p : 1 - p;
  if (targetProb >= 0.6) return true;   // likely the chosen group: cover
  if (targetProb <= 0.25) return false; // confidently opposite adult: skip
  return true;                          // uncertain: fail-safe cover
}
