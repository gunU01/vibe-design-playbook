(() => {
  "use strict";
  const defs = Object.freeze([
    {key:"padding",group:"Layout & type",label:"Card padding",min:12,max:42,step:1,initial:22,unit:"px"},
    {key:"gap",group:"Layout & type",label:"Content gap",min:6,max:24,step:1,initial:12,unit:"px"},
    {key:"lineHeight",group:"Layout & type",label:"Body line height",min:1.3,max:1.9,step:.05,initial:1.55,unit:""},
    {key:"radius",group:"Surface & motion",label:"Card radius",min:0,max:28,step:1,initial:12,unit:"px"},
    {key:"hue",group:"Surface & motion",label:"Accent hue",min:0,max:359,step:1,initial:165,unit:"°"},
    {key:"duration",group:"Surface & motion",label:"Button transition",min:0,max:280,step:10,initial:120,unit:"ms"}
  ].map(Object.freeze));
  const baseline = Object.freeze(Object.fromEntries(defs.map(d=>[d.key,d.initial])));
  const tokenNames=Object.freeze({padding:"--card-pad",gap:"--card-gap",lineHeight:"--card-line",radius:"--card-radius",hue:"--card-hue",duration:"--card-duration"});
  const cssUnits=Object.freeze({padding:"px",gap:"px",lineHeight:"",radius:"px",hue:"",duration:"ms"});

  function valid(values) {
    return Boolean(values && typeof values==="object" && Object.keys(values).length===defs.length &&
      defs.every(d=>{
        const v=values[d.key], offset=(v-d.min)/d.step;
        return Number.isFinite(v) && v>=d.min && v<=d.max && Math.abs(offset-Math.round(offset))<1e-7;
      }));
  }
  function presets(raw) {
    try {
      const data=JSON.parse(raw);
      if(data?.v!==1 || !Array.isArray(data.items))return new Map();
      return new Map(data.items.slice(0,12).flatMap(x=>Array.isArray(x) && typeof x[0]==="string" &&
        x[0].trim() && x[0].length<=48 && valid(x[1]) ? [[x[0].trim(),x[1]]] : []));
    }catch{return new Map();}
  }
  function tokens(values) {
    return Object.fromEntries(defs.map(d=>[tokenNames[d.key],String(values[d.key])+cssUnits[d.key]]));
  }
  const equal=(a,b)=>defs.every(d=>a[d.key]===b[d.key]);
  const exported={defs,baseline,valid,presets,tokens,equal};
  if(typeof module!=="undefined")module.exports=exported;
  else globalThis.tuningModel=exported;
})();
