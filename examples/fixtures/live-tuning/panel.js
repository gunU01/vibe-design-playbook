(() => {
  "use strict";
  const model=globalThis.tuningModel;
  const $=id=>document.getElementById(id);
  let draft={...model.baseline}, applied={...model.baseline}, comparing=false, saved=new Map();
  const key="vibe-playbook.tuning-presets.v1";
  try{saved=model.presets(localStorage.getItem(key));}catch{}
  const widgets=new Map(), groups=new Map();
  const note=message=>{$("notice").textContent=message;};
  const node=(tag,props={})=>Object.assign(document.createElement(tag),props);

  for(const def of model.defs){
    if(!groups.has(def.group)){
      const legend=node("legend",{textContent:def.group}), group=node("fieldset");
      group.append(legend);$("parameters").append(group);groups.set(def.group,group);
    }
    const id="tune-"+def.key;
    const label=node("label",{htmlFor:id,textContent:def.label});
    const input=node("input",{id,type:"range",min:def.min,max:def.max,step:def.step,value:def.initial});
    const output=node("output");output.setAttribute("for",id);
    const row=node("div",{className:"knob"});
    row.append(label,output,input);groups.get(def.group).append(row);
    widgets.set(def.key,{input,output});
    input.addEventListener("input",()=>{
      const update={...draft,[def.key]:input.valueAsNumber};
      if(!model.valid(update))return;
      draft=update;
      paint();
    });
  }

  function paint(){
    for(const def of model.defs){
      const {input,output}=widgets.get(def.key);
      input.value=draft[def.key];
      output.textContent=String(Number(draft[def.key].toFixed(2)))+def.unit;
    }
    for(const [token,value] of Object.entries(model.tokens(comparing?model.baseline:draft))){
      $("stage").style.setProperty(token,value);
    }
    $("compare").setAttribute("aria-pressed",String(comparing));
    $("view-label").textContent=comparing?"Showing original baseline. Your draft is unchanged.":"Showing draft values.";
    $("apply").disabled=comparing||model.equal(draft,applied);
    $("export").textContent=JSON.stringify(model.tokens(applied),null,2);
  }

  function paintPresets(selected=""){
    $("preset-list").replaceChildren(node("option",{value:"",textContent:"Choose a preset"}),
      ...[...saved.keys()].map(name=>node("option",{value:name,textContent:name})));
    $("preset-list").value=selected;
    $("load").disabled=!saved.has(selected);
  }

  $("compare").onclick=()=>{comparing=!comparing;paint();};
  $("reset").onclick=()=>{
    draft={...model.baseline};comparing=false;paint();
    note("Draft reset to the original baseline. Applied values are unchanged.");
  };
  $("apply").onclick=()=>{
    if(comparing || !model.valid(draft))return;
    applied={...draft};paint();note("Draft applied. The exported tokens now show these values.");
  };
  $("save").onclick=()=>{
    const name=$("preset-name").value.trim();
    if(!name){note("Enter a name for the draft preset.");$("preset-name").focus();return;}
    if(saved.has(name)){note("That name is already saved. Use a new name.");$("preset-name").focus();return;}
    if(saved.size>=12){note("This demo stores up to 12 presets.");return;}
    saved.set(name,{...draft});paintPresets(name);
    try{
      localStorage.setItem(key,JSON.stringify({v:1,items:[...saved]}));
      note("Draft preset saved in this browser.");
    }catch{note("Draft preset available for this session only; browser storage is unavailable.");}
  };
  $("preset-list").onchange=()=>$("load").disabled=!saved.has($("preset-list").value);
  $("load").onclick=()=>{
    const values=saved.get($("preset-list").value);
    if(!values)return;
    draft={...values};comparing=false;paint();note("Preset loaded into the draft, not applied.");
  };
  paintPresets();
  paint();
})();
