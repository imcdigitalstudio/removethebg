(function(){
  var r=document.getElementById('baRange'),s=document.getElementById('baSlider');
  if(!r||!s)return;
  var stop=false,t0=0;
  function set(v){s.style.setProperty('--p',v+'%');}
  r.addEventListener('input',function(){stop=true;set(r.value);});
  function go(t){
    if(stop)return; if(!t0)t0=t;
    var k=(t-t0)/2600;
    if(k>=1){set(50);r.value=50;return;}
    var v=50+Math.sin(k*Math.PI*2)*30*(1-k);
    set(v);r.value=v;requestAnimationFrame(go);
  }
  if(!matchMedia('(prefers-reduced-motion: reduce)').matches)setTimeout(function(){requestAnimationFrame(go);},900);
})();
