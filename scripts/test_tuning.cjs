const {test}=require("node:test");
const assert=require("node:assert/strict");
const model=require("../examples/fixtures/live-tuning/model.js");
test("baseline and all six token ranges are finite and valid",()=>{
  assert.equal(model.defs.length,6);
  assert.ok(model.valid(model.baseline));
  assert.equal(model.tokens(model.baseline)["--card-pad"],"22px");
  assert.equal(model.tokens(model.baseline)["--card-duration"],"120ms");
  for(const invalid of [{padding:1},{hue:360},{lineHeight:1.333},{gap:"12"}])
    assert.equal(model.valid({...model.baseline,...invalid}),false);
});
test("preset loading keeps valid data only and doesn't mutate the baseline",()=>{
  const draft={...model.baseline,padding:30};
  const loaded=model.presets(JSON.stringify({v:1,items:[["Roomy",draft],["Bad",{...draft,radius:300}]]}));
  assert.equal(loaded.size,1);
  assert.equal(loaded.get("Roomy").padding,30);
  assert.equal(model.baseline.padding,22);
  assert.equal(model.presets("invalid").size,0);
  assert.equal(model.presets(JSON.stringify({v:2,items:[["roomy",draft]]})).size,0);
});
