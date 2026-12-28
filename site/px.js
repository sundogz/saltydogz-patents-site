// Meta pixel, the same one as the maps and Salty Pour sites. Used by the shop and every print page.
// Only on saltydogzpatents.com, never for robots, and off when a browser says "do not sell or share"
(function(){
  window.px=function(){};
  if(location.hostname!=='saltydogzpatents.com'||navigator.webdriver||navigator.globalPrivacyControl)return;
  !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
  fbq('init','1490586679929194');fbq('track','PageView');
  // px(event, prices, id): what happened, the price of each print, and an id so one order is never counted twice
  window.px=function(n,c,id){try{fbq('track',n,{value:c.reduce(function(a,b){return a+b},0),currency:'USD',num_items:c.length,content_category:'Salty Dogz Patent'},id?{eventID:id}:undefined)}catch(e){}};
})();
