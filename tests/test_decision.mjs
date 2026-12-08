import { test } from "node:test";
import assert from "node:assert/strict";
import { decideCover } from "../docs/cover-decision.mjs";

const F = (age, p) => ({ age, gender: "female", genderProbability: p });
const M = (age, p) => ({ age, gender: "male", genderProbability: p });

test("all mode covers everyone", () => {
  assert.equal(decideCover("all", M(30, 0.99)), true);
  assert.equal(decideCover("all", F(5, 0.99)), true);
  assert.equal(decideCover("all", null), true);
});

test("girls mode covers adult female, skips confident adult male", () => {
  assert.equal(decideCover("girls", F(28, 0.95)), true);
  assert.equal(decideCover("girls", M(28, 0.95)), false);
});

test("boys mode covers adult male, skips confident adult female", () => {
  assert.equal(decideCover("boys", M(28, 0.95)), true);
  assert.equal(decideCover("boys", F(28, 0.95)), false);
});

test("under-10 skipped, uncertain age band covered", () => {
  assert.equal(decideCover("girls", F(6, 0.9)), false);
  assert.equal(decideCover("boys", M(7, 0.9)), false);
  assert.equal(decideCover("girls", M(11, 0.95)), true); // age uncertain: fail-safe
});

test("uncertainty fails safe to cover", () => {
  assert.equal(decideCover("girls", null), true);
  assert.equal(decideCover("girls", M(28, 0.6)), true);  // male 60% not confident enough to skip
  assert.equal(decideCover("boys", F(28, 0.55)), true);
  assert.equal(decideCover("girls", { age: NaN, gender: "male", genderProbability: 0.99 }), true);
});
