(() => {
  const params = new URLSearchParams(location.search);
  const kind = ["chat","calendar","booking"].includes(params.get("case")) ? params.get("case") : "chat";
  const view = params.get("view") === "before" ? "before" : "after";
  const before = view === "before";
  const app = document.querySelector("#app");
  const $ = id => document.getElementById(id);
  const text = (id,value) => { $(id).textContent = value; };
  const visible = (id,show) => { $(id).hidden = !show; };
  document.documentElement.dataset.view = view;
  app.dataset.case = kind;
  for (const link of document.querySelectorAll("[data-case],[data-view]")) {
    const current = (link.dataset.case ?? kind) === kind && (link.dataset.view ?? view) === view;
    if (current) link.setAttribute("aria-current","page");
    link.href = "?" + new URLSearchParams({case:link.dataset.case ?? kind,view:link.dataset.view ?? view});
  }
  const promotion = html => before ? '<aside class="promo">' + html + '</aside>' : "";

  if (kind === "chat") {
    app.innerHTML = `
      ${promotion('<p>LIVE SIGNAL</p><strong>A new frontier for human connection</strong>')}
      <article class="surface">
        <h1>Random 1:1 chat</h1>
        ${before ? '<p class="extra">Your instant random one-on-one experience.</p>' : ''}
        <p id="status" role="status"></p>
        <div id="chat-actions" class="actions">
          <button id="start" type="button">${before ? "Initialize session" : "Find someone"}</button>
          <button class="secondary" id="end" type="button" hidden>Cancel search</button>
        </div>
        <section id="chat" aria-label="Conversation" hidden>
          <ul id="messages" role="log" aria-label="Messages"></ul>
          <form id="chat-form">
            <label for="message">Message</label>
            <div class="inline"><input id="message" maxlength="160" required><button>Send</button></div>
          </form>
        </section>
      </article>`;
    let state = "idle", timer;
    function change(next){
      state = next;
      text("status", {idle:"",waiting:"Looking for someone…",matched:"Connected to a demo partner.",ended:"Chat ended."}[state]);
      visible("start",state==="idle" || state==="ended");
      visible("end",state==="waiting" || state==="matched");
      visible("chat",state==="matched");
      text("end",state==="matched" ? "Leave chat" : "Cancel search");
    }
    change("idle");
    $("start").onclick = () => {
      if (!["idle","ended"].includes(state)) return;
      $("messages").replaceChildren();
      $("message").value = "";
      change("waiting");
      $("end").focus();
      timer = setTimeout(() => { change("matched"); $("message").focus(); }, 900);
    };
    $("end").onclick = () => { clearTimeout(timer); change(state==="waiting" ? "idle" : "ended"); $("start").focus(); };
    $("chat-form").onsubmit = e => {
      e.preventDefault();
      const content = $("message").value.trim();
      if (state!=="matched" || !content) return;
      const line = document.createElement("li");
      line.textContent = content;
      $("messages").append(line);
      $("message").value = "";
      $("message").focus();
    };
  } else if (kind === "calendar") {
    app.innerHTML = `
      ${promotion('<p>PRODUCTIVITY HUB</p><strong>Make every moment count</strong>')}
      <article class="surface">
        <p class="context">Calendar</p>
        <h1 id="date"></h1>
        <nav class="actions" aria-label="Change date">
          <button type="button" class="secondary" id="prev">Previous day</button>
          <button type="button" class="secondary" id="next">Next day</button>
        </nav>
        ${before ? '<h2>Daily schedule overview</h2>' : ""}
        <p id="empty" role="status" hidden>No events scheduled.</p>
        <ul id="events" aria-label="Events"></ul>
        <form id="event-form">
          <label for="event-name">Event name</label>
          <div class="inline"><input id="event-name" maxlength="70" required><button>Add event</button></div>
        </form>
        <p id="saved" role="status"></p>
      </article>`;
    const date = ["Monday, 8 June","Tuesday, 9 June"], events = [["09:00 Team check-in","14:30 Review appointment"],[]];
    let day=0;
    function render(){
      text("date",date[day]);
      $("prev").disabled = day===0;
      $("next").disabled = day===1;
      $("events").replaceChildren(...events[day].map(name => {
        const li = document.createElement("li"), time = name.match(/^(\d{2}:\d{2}) (.+)$/);
        if (!before && time) {
          li.className = "agenda-row";
          const clock = document.createElement("time"), label = document.createElement("span");
          clock.dateTime = clock.textContent = time[1]; label.textContent = time[2];
          li.append(clock,label);
        } else li.textContent = name;
        return li;
      }));
      visible("empty",events[day].length===0);
    }
    $("prev").onclick=()=>{day=0;text("saved","");render();$("next").focus();};
    $("next").onclick=()=>{day=1;text("saved","");render();$("prev").focus();};
    $("event-form").onsubmit=e=>{
      e.preventDefault();
      const value=$("event-name").value.trim();
      if (!value) return;
      events[day].push(value); $("event-name").value=""; render();
      text("saved","Event added to " + date[day] + "."); $("event-name").focus();
    };
    render();
  } else {
    app.innerHTML = `
      ${promotion('<p>PREMIUM BOOKING EXPERIENCE</p><strong>Unlock a seamless journey</strong>')}
      <article class="surface">
        <h1>Book a bike repair</h1>
        <p class="context">Saturday, 13 June · 30 minutes</p>
        <form id="booking-form" novalidate>
          <fieldset>
            <legend>Available times</legend>
            <label class="slot"><input type="radio" name="slot" value="10:00"> 10:00</label>
            <label class="slot"><input type="radio" name="slot" value="14:30"> 14:30</label>
          </fieldset>
          <button>${before ? "Continue" : "Confirm booking"}</button>
        </form>
        <p id="status" role="status"></p>
        <button id="edit" class="secondary" type="button" hidden>Change time</button>
      </article>`;
    const form=$("booking-form"), radios=[...form.querySelectorAll("input")];
    radios.forEach(r=>r.onchange=()=>text("status",""));
    form.onsubmit=e=>{
      e.preventDefault();
      const time=new FormData(form).get("slot");
      if(!time){ text("status","Choose a time to continue."); radios[0].focus(); return; }
      visible("booking-form",false); visible("edit",true); text("status","Demo booking confirmed for " + time + "."); $("edit").focus();
    };
    $("edit").onclick=()=>{
      visible("booking-form",true); visible("edit",false); text("status","");
      (radios.find(r=>r.checked) ?? radios[0]).focus();
    };
  }
})();
