(() => {
 if(window.__distractionFreeReady)return;window.__distractionFreeReady=true;let timer;
 chrome.runtime.onMessage.addListener(message=>{
  if(message.type!=="START_FOCUS")return;
  clearTimeout(timer);document.getElementById("df-focus-overlay")?.remove();
  const overlay=document.createElement("div");overlay.id="df-focus-overlay";
  Object.assign(overlay.style,{position:"fixed",inset:"0",zIndex:"2147483647",background:"rgba(9,20,35,.96)",color:"#fff",display:"grid",placeContent:"center",textAlign:"center",font:"16px system-ui",padding:"24px"});
  const title=document.createElement("h2");title.textContent="Pause. Refocus.";
  const copy=document.createElement("p");copy.textContent="Take a breath before continuing.";
  const close=document.createElement("button");close.textContent="I'm ready";close.style.cssText="padding:12px 20px;border:0;border-radius:8px;cursor:pointer";
  close.onclick=()=>overlay.remove();overlay.append(title,copy,close);document.documentElement.append(overlay);
  timer=setTimeout(()=>overlay.remove(),Number(message.duration)||20000);
 });
})();