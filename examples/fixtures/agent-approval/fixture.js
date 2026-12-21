(() => {
  "use strict";
  const variant = new URLSearchParams(location.search).get("variant")==="before"?"before":"after";
  document.documentElement.dataset.variant=variant;
  const $ = id=>document.getElementById(id);
  $(variant+"-link").setAttribute("aria-current","page");
  const primary=$("primary"), stop=$("stop"), confirm=$("confirm"), dismiss=$("dismiss");
  const state=$("state"), badge=$("badge"), approval=$("approval"), fail=$("fail-next"), app=$("app");
  let phase="draft", pending=null, attempts=0;
  app.dataset.attempts="0";

  function simulate(done){
    app.dataset.attempts=String(++attempts);
    const shouldFail=fail.checked;
    fail.checked=false;
    return setTimeout(()=>done(!shouldFail),450);
  }

  if(variant==="before"){
    // Deliberately incomplete baseline: no explicit confirmation, no busy guard,
    // and no live announcement. The simulator never performs a real write.
    primary.textContent="Publish";
    primary.onclick=()=>{
      state.textContent="Publishing…";
      simulate(ok=>{
        state.textContent=ok?"Published in demo.":"Publish failed.";
        badge.textContent=ok?"Published":"Draft";
      });
    };
    return;
  }

  state.setAttribute("role","status");
  const messages={
    draft:["Draft","Ready to review."],
    running:["Publishing","Publishing the release note in the demo."],
    failed:["Draft","Publish failed. Your draft is unchanged. Review and retry when ready."],
    cancelled:["Draft","Publish cancelled. Your draft is unchanged."],
    published:["Published","Release note published in the demo. No external action took place."]
  };
  function paint(next, moveFocus=false){
    phase=next;
    [badge.textContent,state.textContent]=messages[next];
    primary.disabled=next==="running";
    primary.setAttribute("aria-disabled",String(next==="published"));
    primary.textContent=next==="failed"?"Review and retry":next==="published"?"Published":"Review and publish";
    stop.hidden=next!=="running";
    if(moveFocus)(next==="running"?stop:primary).focus({preventScroll:true});
  }
  primary.onclick=()=>{
    if(phase==="running" || phase==="published" || approval.open)return;
    confirm.disabled=false;
    approval.showModal();
    dismiss.focus({preventScroll:true});
  };
  dismiss.onclick=()=>approval.close();
  approval.addEventListener("close",()=>{
    if(phase!=="running")primary.focus({preventScroll:true});
  });
  confirm.onclick=()=>{
    if(!approval.open || phase==="running" || phase==="published")return;
    confirm.disabled=true;
    paint("running");
    approval.close();
    stop.focus({preventScroll:true});
    pending=simulate(ok=>{
      pending=null;
      paint(ok?"published":"failed",document.activeElement===stop || document.activeElement===document.body);
    });
  };
  stop.onclick=()=>{
    if(phase!=="running" || pending===null)return;
    clearTimeout(pending);
    pending=null;
    paint("cancelled",true);
  };
})();
