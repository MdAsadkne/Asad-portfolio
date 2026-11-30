const activated=new Map();
chrome.tabs.onActivated.addListener(async({tabId})=>{
 const previous=activated.get(tabId);activated.set(tabId,Date.now());
 if(!previous)return;
 try{await chrome.scripting.executeScript({target:{tabId},files:["content.js"]});chrome.tabs.sendMessage(tabId,{type:"START_FOCUS",duration:20000});}
 catch(_error){/* Browser-internal pages cannot accept injected scripts. */}
});