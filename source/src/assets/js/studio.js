/* Prompt Studio engine: reads a scene prompt (no AI model) and renders a live 3D product studio with Three.js.
   API: Studio.init(canvas, wrap) · setProduct(canvas) · applyPrompt(text) · set(key, value) · state · options · toBlob(size) · sampleProduct() */
window.createStudio = () => {
/* =================== PROMPT READER (no AI model, ~10 KB) =================== */
const COLORS = {white:'#f4f3ef',ivory:'#f3ecdc',cream:'#efe4cf',beige:'#e2d3b8',nude:'#e3c4ad',champagne:'#ecdcc0',pearl:'#efe9e1',tan:'#c9a47a',khaki:'#bfae84',brown:'#7a5235',chocolate:'#4e3324',coffee:'#5b3d2b',rust:'#a4502c',terracotta:'#c46a4a',black:'#1a1a1c',charcoal:'#2b2d31',grey:'#9a9ca1',gray:'#9a9ca1',silver:'#c3c6cc',pink:'#f2b8c6',blush:'#f3c9cf',rose:'#e895a8',red:'#c8323a',maroon:'#6e1f2a',burgundy:'#6a1d2e',wine:'#5e1a2b',plum:'#5d2e4f',orange:'#f08a3e',saffron:'#f29a2e',peach:'#f6c3a1',coral:'#f27c6b',yellow:'#f2d04b',turmeric:'#e8b923',mustard:'#d4a72c',gold:'#d4af37',green:'#4f9a5e',sage:'#a9b8a0',olive:'#7d8450',mint:'#bfe6d0',emerald:'#1f7a55',henna:'#6b7a3a',teal:'#227c7d',turquoise:'#3cc0c0',aqua:'#7fdbe0',blue:'#3d6fd1',navy:'#1d2a4d',indigo:'#3b3f9e',sky:'#9fd0f2',purple:'#7b4fc4',lavender:'#c9b8ec',lilac:'#c8a8dd',violet:'#8a5cf0',cyan:'#2ee6ff',magenta:'#e23cb4'};
// Hindi / Hinglish colour words (romanised and Devanagari)
const HI_COLORS = {lal:'red',laal:'red',safed:'white',safaid:'white',kala:'black',kaala:'black',gulabi:'pink',neela:'blue',nila:'blue',neel:'blue',hara:'green',haraa:'green',peela:'yellow',pila:'yellow',bhura:'brown',narangi:'orange',santri:'orange',baingani:'purple',jamuni:'purple',aasmani:'sky',asmani:'sky',kesari:'saffron',kesariya:'saffron',haldi:'turmeric',mehendi:'henna',mehndi:'henna',mehroon:'maroon',sleti:'grey',
  'लाल':'red','सफेद':'white','काला':'black','काली':'black','गुलाबी':'pink','नीला':'blue','नीली':'blue','हरा':'green','हरी':'green','पीला':'yellow','पीली':'yellow','भूरा':'brown','नारंगी':'orange','बैंगनी':'purple','आसमानी':'sky','केसरिया':'saffron','मेहरून':'maroon'};
for (const [k,v] of Object.entries(HI_COLORS)) COLORS[k]=COLORS[v];
const METALS = {gold:'#d4af37',sunehra:'#d4af37',sunhera:'#d4af37',sunahra:'#d4af37','सुनहरा':'#d4af37',brass:'#c9a44c',bronze:'#b0793e',copper:'#c06f43',rosegold:'#d9a08a',silver:'#c9ccd2',chandi:'#c9ccd2',chaandi:'#c9ccd2','चांदी':'#c9ccd2',chrome:'#c9ccd2',metallic:'#c9ccd2',metal:'#c9ccd2'};
const SURFACES = {marble:'Marble',wood:'Wood',concrete:'Concrete',granite:'Granite',terrazzo:'Terrazzo',tiles:'Tiles',linen:'Linen',velvet:'Velvet',sand:'Sand',grass:'Grass',brick:'Brick',paper:'Seamless paper'};
const SURF_WORDS = {marble:'marble',sangmarmar:'marble','संगमरमर':'marble',wood:'wood',wooden:'wood',oak:'wood',walnut:'wood',teak:'wood',timber:'wood',table:'wood',lakdi:'wood',lakadi:'wood',lakri:'wood','लकडी':'wood',concrete:'concrete',cement:'concrete',stone:'concrete',slate:'concrete',patthar:'concrete',pathar:'concrete','पत्थर':'concrete',granite:'granite',quartz:'granite',countertop:'granite',terrazzo:'terrazzo',tile:'tiles',tiles:'tiles',tiled:'tiles',ceramic:'tiles',mosaic:'tiles',zellige:'tiles',linen:'linen',fabric:'linen',cloth:'linen',cotton:'linen',kapda:'linen',kapada:'linen','कपडा':'linen',velvet:'velvet',silk:'velvet',satin:'velvet',makhmal:'velvet','मखमल':'velvet',sand:'sand',beach:'sand',desert:'sand',dune:'sand',ret:'sand',reti:'sand','रेत':'sand',grass:'grass',lawn:'grass',ghaas:'grass',ghas:'grass','घास':'grass',brick:'brick',bricks:'brick',paper:'paper',seamless:'paper',plain:'paper'};
const PROPS = {none:'None',cylinder:'Round podium',hexagon:'Hexagon podium',cube:'Cube block',steps:'Steps',pillar:'Tall pillar',tray:'Round tray',slab:'Long slab',arch:'Arch'};
const PROP_WORDS = {podium:'cylinder',pedestal:'cylinder',cylinder:'cylinder',round:'cylinder',circle:'cylinder',plinth:'cylinder',stand:'cylinder',manch:'cylinder',cube:'cube',box:'cube',block:'cube',square:'cube',chowki:'cube',chauki:'cube',steps:'steps',stairs:'steps',stepped:'steps',tiered:'steps',seedhi:'steps',arch:'arch',archway:'arch',hexagon:'hexagon',hex:'hexagon',hexagonal:'hexagon',pillar:'pillar',column:'pillar',tall:'pillar',tower:'pillar',tray:'tray',plate:'tray',platter:'tray',dish:'tray',thali:'tray',thaal:'tray',slab:'slab',plank:'slab',shelf:'slab',ledge:'slab',bench:'slab'};
const LIGHTS = {studio:'Clean studio',morning:'Soft morning',noon:'Bright daylight',sunset:'Golden sunset',candle:'Candle glow',cool:'Cool blue hour',dramatic:'Dramatic',neon:'Neon night'};
const LIGHT_WORDS = {studio:'studio',clean:'studio',minimal:'studio',commercial:'studio',catalog:'studio',catalogue:'studio',roshni:'studio',morning:'morning',sunrise:'morning',soft:'morning',natural:'morning',subah:'morning',subha:'morning','सुबह':'morning',noon:'noon',bright:'noon',sunny:'noon',sunlight:'noon',daylight:'noon',dhoop:'noon',dhup:'noon','धूप':'noon',sunset:'sunset',golden:'sunset',warm:'sunset',evening:'sunset',shaam:'sunset',sham:'sunset','शाम':'sunset',candle:'candle',candles:'candle',candlelight:'candle',glow:'candle',glowing:'candle',cozy:'candle',cosy:'candle',romantic:'candle',cool:'cool',cold:'cool',icy:'cool',frost:'cool',frosty:'cool',dramatic:'dramatic',moody:'dramatic',dark:'dramatic',spotlight:'dramatic',raat:'dramatic',andhera:'dramatic','रात':'dramatic',neon:'neon',cyberpunk:'neon',night:'neon',club:'neon',disco:'neon'};
const GOBOS = {none:'None',leaves:'Leaves',window:'Window',blinds:'Blinds',jaali:'Jaali lattice'};
const GOBO_WORDS = {leaf:'leaves',leaves:'leaves',plant:'leaves',plants:'leaves',palm:'leaves',tropical:'leaves',botanical:'leaves',foliage:'leaves',window:'window',windows:'window',khidki:'window','खिडकी':'window',blinds:'blinds',stripes:'blinds',striped:'blinds',shutters:'blinds',jaali:'jaali',jali:'jaali',lattice:'jaali',trellis:'jaali',moroccan:'jaali','जाली':'jaali'};
const CAMS = {front:'Front',angle:'Three-quarter',low:'Low hero',top:'Top view (flat lay)'};
const CAM_WORDS = {front:'front',straight:'front',samne:'front',angle:'angle',angled:'angle',side:'angle',three:'angle',quarter:'angle',low:'low',hero:'low',top:'top',overhead:'top',flatlay:'top',above:'top',upar:'top'};
const DECORS = {none:'None',spheres:'Spheres',pebbles:'Pebbles',petals:'Flower petals',diyas:'Diyas',confetti:'Confetti',leaves:'Green leaves',cubes:'Little blocks'};
const DECOR_WORDS = {sphere:'spheres',spheres:'spheres',balls:'spheres',ball:'spheres',bubbles:'spheres',orbs:'spheres',pearls:'spheres',pebble:'pebbles',pebbles:'pebbles',rocks:'pebbles',stones:'pebbles',petal:'petals',petals:'petals',flower:'petals',flowers:'petals',floral:'petals',phool:'petals',phoolon:'petals',gulab:'petals',genda:'petals',marigold:'petals','फूल':'petals','गुलाब':'petals',diya:'diyas',diyas:'diyas',diye:'diyas',deepak:'diyas',lamp:'diyas',lamps:'diyas',tealight:'diyas','दीया':'diyas','दिया':'diyas','दीये':'diyas',confetti:'confetti',sprinkles:'confetti',gulal:'confetti',abeer:'confetti',greenery:'leaves',monstera:'leaves',eucalyptus:'leaves',patta:'leaves',patte:'leaves','पत्ते':'leaves',cubes:'cubes',blocks:'cubes',dice:'cubes',geometric:'cubes',shapes:'cubes'};
const THEMES = {
  spa:{surface:'linen',main:'sage',decor:'pebbles',light:'morning',gobo:'leaves'},
  skincare:{surface:'marble',back:'blush',light:'morning',gobo:'leaves'},
  luxury:{light:'dramatic',back:'charcoal',main:'charcoal',accent:'gold',prop:'cylinder',surface:'marble',decor:'spheres'},
  festive:{back:'maroon',accent:'gold',decor:'diyas',light:'candle'},
  diwali:{back:'maroon',accent:'gold',decor:'diyas',light:'candle',prop:'cylinder',surface:'marble'},
  holi:{back:'peach',decor:'confetti',light:'noon',prop:'cylinder',surface:'paper'},
  wedding:{back:'maroon',main:'burgundy',surface:'velvet',accent:'gold',decor:'petals',light:'candle',prop:'cylinder'},
  rakhi:{back:'peach',accent:'gold',decor:'petals',light:'morning',prop:'cylinder'},
  eid:{back:'emerald',accent:'gold',decor:'spheres',light:'candle',gobo:'jaali',prop:'cylinder'},
  navratri:{back:'red',accent:'gold',decor:'petals',light:'sunset',gobo:'jaali'},
  pooja:{back:'saffron',accent:'gold',decor:'diyas',light:'candle',prop:'tray'},
  christmas:{back:'emerald',accent:'gold',decor:'spheres',light:'candle'},
  valentine:{back:'blush',accent:'rose',decor:'petals',light:'morning',prop:'cylinder'},
  birthday:{back:'lavender',decor:'confetti',light:'noon',prop:'cylinder'},
  party:{light:'neon',decor:'confetti',prop:'cube'},
  royal:{back:'terracotta',accent:'gold',light:'sunset',gobo:'jaali',prop:'arch'},
  summer:{surface:'sand',back:'sky',light:'noon'},
  beach:{surface:'sand',back:'sky',light:'noon',decor:'pebbles'},
  monsoon:{light:'cool',back:'sage',decor:'pebbles',gobo:'leaves'},
  winter:{light:'cool',back:'sky',decor:'spheres'},
  garden:{surface:'grass',light:'noon',gobo:'leaves',decor:'petals'},
  tech:{light:'neon',back:'navy',prop:'cube'},
  gadget:{light:'dramatic',back:'charcoal',prop:'cube',surface:'concrete'},
  minimal:{surface:'paper',light:'studio'},
  amazon:{surface:'paper',back:'white',main:'white',light:'studio',prop:'none',gobo:'none',decor:'none'},
  ecommerce:{surface:'paper',back:'white',main:'white',light:'studio',prop:'none',decor:'none'},
  jewellery:{surface:'velvet',main:'navy',back:'charcoal',light:'dramatic',prop:'cylinder',accent:'gold'},
  perfume:{surface:'marble',prop:'cylinder',decor:'spheres',light:'morning',gobo:'leaves'},
  cosmetics:{back:'blush',decor:'spheres',light:'morning',prop:'cylinder',surface:'terrazzo'},
  food:{surface:'wood',light:'morning',gobo:'window',decor:'leaves'},
  kitchen:{surface:'granite',light:'morning',gobo:'window'},
  shoes:{surface:'concrete',prop:'cube',light:'noon',gobo:'blinds'},
  fashion:{surface:'linen',back:'beige',light:'morning',gobo:'window'},
  ayurveda:{surface:'linen',main:'sage',decor:'leaves',light:'morning',gobo:'leaves'},
  kids:{back:'sky',decor:'confetti',light:'noon',prop:'cube'}
};
const THEME_ALIAS = {deepavali:'diwali',dipawali:'diwali',dhanteras:'diwali','दिवाली':'diwali','दीवाली':'diwali',shaadi:'wedding',shadi:'wedding',vivah:'wedding',bridal:'wedding',bride:'wedding',marriage:'wedding','शादी':'wedding',rakshabandhan:'rakhi','राखी':'rakhi','होली':'holi',ramzan:'eid',ramadan:'eid','ईद':'eid',garba:'navratri',durga:'navratri','नवरात्रि':'navratri',puja:'pooja',mandir:'pooja',temple:'pooja','पूजा':'pooja',xmas:'christmas',valentines:'valentine',love:'valentine',newyear:'party',celebration:'party',rajasthani:'royal',palace:'royal',heritage:'royal',rain:'monsoon',barish:'monsoon',baarish:'monsoon','बारिश':'monsoon',snow:'winter',sardi:'winter',outdoor:'garden',nature:'garden',jewelry:'jewellery',jewel:'jewellery',necklace:'jewellery',earrings:'jewellery',gehna:'jewellery',gehne:'jewellery',zevar:'jewellery',fragrance:'perfume',attar:'perfume',itr:'perfume',makeup:'cosmetics',beauty:'cosmetics',lipstick:'cosmetics',masala:'food',spices:'food',snacks:'food',tea:'food',chai:'food',coffee:'food',sweets:'food',mithai:'food',sneakers:'shoes',footwear:'shoes',jutti:'shoes',juti:'shoes',saree:'fashion',sari:'fashion',kurti:'fashion',kurta:'fashion',clothes:'fashion',clothing:'fashion',apparel:'fashion',ayurvedic:'ayurveda',herbal:'ayurveda',organic:'ayurveda',toys:'kids',toy:'kids',baby:'kids',electronics:'gadget',gadgets:'gadget',headphones:'gadget',phone:'gadget',mobile:'gadget',premium:'luxury',luxurious:'luxury',elegant:'luxury',classy:'luxury',rich:'luxury',modern:'minimal',sleek:'minimal',simple:'minimal'};
const MODS = {pastel:'pastel',light:'pastel',pale:'pastel',soft:'pastel',halka:'pastel',halki:'pastel',dark:'dark',deep:'dark',gehra:'dark',gehri:'dark',gahra:'dark'};
const STOP = new Set(['a','an','the','with','and','on','in','of','for','at','to','my','our','your','product','products','photo','photos','pic','picture','background','bg','scene','light','lighting','lights','shadow','shadows','style','look','vibe','vibes','image','images','shot','very','some','top','view','please','make','put','place','placed','give','want','like','nice','good','great','beautiful','pretty','cute','high','quality','hd','realistic','aesthetic','theme','themed','set','setup','setting','kind','sort','is','it','this','that','into','from','by','under','behind','around','near','next','little','small','big','large','few','lots','many','more','bit','just','also','new','looking','using','use','item','items','sale','offer','listing','instagram','post','ad','banner','bottle','box','jar','pack','packet','pure','shiny','glossy','matte','glass','soft','rang','colour','colours','color','colors','backdrop','surface','floor','wall','base','showcase','display','display',
  'aur','par','pe','ke','ki','ka','ko','mein','me','wala','wali','wale','ek','sa','si','se','ho','hai','hain','karo','kar','banao','bana','chahiye','mujhe','mera','meri','mere','saath','sath','rakho','rakh','do','de','dikhao','thoda','thodi','bahut','accha','acha','achha','sundar','badhiya','jaisa','jaisi','type','wallpaper',
  'और','पर','के','की','का','को','में','वाला','वाली','एक','से','है','बनाओ','साथ','मेरा','मेरी']);

// typo tolerance: every known word, matched with edit distance
const VOCAB = [...new Set([...Object.keys(COLORS),...Object.keys(METALS),...Object.keys(SURF_WORDS),...Object.keys(PROP_WORDS),...Object.keys(LIGHT_WORDS),...Object.keys(GOBO_WORDS),...Object.keys(CAM_WORDS),...Object.keys(DECOR_WORDS),...Object.keys(THEMES),...Object.keys(THEME_ALIAS),'pastel','pale'])];
const KNOWN = new Set(VOCAB);
for (const w of STOP) if (w.length>=5) VOCAB.push(w); // so typos of filler words are ignored, not flagged
function dist(a,b,max){
  if(Math.abs(a.length-b.length)>max)return max+1;
  const m=a.length,n=b.length;let p2=null,p=Array.from({length:n+1},(_,j)=>j);
  for(let i=1;i<=m;i++){const c=[i];let lo=i;
    for(let j=1;j<=n;j++){let v=Math.min(p[j]+1,c[j-1]+1,p[j-1]+(a[i-1]===b[j-1]?0:1));
      if(p2&&i>1&&j>1&&a[i-1]===b[j-2]&&a[i-2]===b[j-1])v=Math.min(v,p2[j-2]+1);c.push(v);if(v<lo)lo=v;}
    if(lo>max)return max+1;p2=p;p=c;}
  return p[n];
}
function fix(w){
  if(KNOWN.has(w)||STOP.has(w))return w;
  // plurals and "-ish": spheres/pinkish/flowery
  for(const suf of ['s','es','ish','y','ed']) if(w.length>suf.length+2&&w.endsWith(suf)&&KNOWN.has(w.slice(0,-suf.length)))return w.slice(0,-suf.length);
  if(w.length<4)return w;
  const max=w.length<=5?1:2;let best=null,bd=max+1;
  for(const v of VOCAB){if(v.length<3)continue;const d=dist(w,v,max);if(d<bd||(d===bd&&best&&v[0]===w[0]&&best[0]!==w[0])){bd=d;best=v;}}
  if(!best)return w;
  if(bd===2&&best[0]!==w[0])return w; // two edits only when the first letter matches
  return best;
}
function mix(hex, to, t){const a=parseInt(hex.slice(1),16),b=parseInt(to.slice(1),16);const r=Math.round(((a>>16)&255)*(1-t)+((b>>16)&255)*t),g=Math.round(((a>>8)&255)*(1-t)+((b>>8)&255)*t),bl=Math.round((a&255)*(1-t)+(b&255)*t);return '#'+((1<<24)+(r<<16)+(g<<8)+bl).toString(16).slice(1);}

function readPrompt(text){
  const raw = text.normalize('NFC').toLowerCase().replace(/़/g,'').replace(/flat[\s-]?lay/g,'flatlay').replace(/golden hour/g,'golden').replace(/blue hour/g,'cool').replace(/rose[\s-]?gold/g,'rosegold').replace(/new[\s-]?year/g,'newyear').replace(/raksha[\s-]?bandhan/g,'rakshabandhan').replace(/three[\s-]quarter/g,'three').replace(/e[\s-]?commerce/g,'ecommerce');
  const words = raw.split(/[^\p{L}\p{M}]+/u).filter(Boolean);
  const out = {metal:null,surface:null,prop:null,light:null,gobo:null,cam:null,decor:null,colors:[],hits:[],miss:[],fixed:[],marigold:false};
  let mod = null;
  const theme = {};
  const say=(k,label,fx)=>out.hits.push([k,fx?label+' ← '+fx:label]);
  words.forEach((orig,i) => {
    const w = fix(orig), next = words[i+1]?fix(words[i+1]):'', o = w!==orig?orig:null;
    if (w!==orig) out.fixed.push([orig,w]);
    if (w==='top' && next==='view') { out.cam='top'; say('Camera','top view'); return; }
    if (MODS[w] && COLORS[next]) { mod=MODS[w]; return; }
    const tk = THEMES[w]?w:THEME_ALIAS[w];
    if (tk) { Object.assign(theme, THEMES[tk]); say('Theme',w===tk?w:tk+' ('+w+')',o); return; }
    if (w==='genda'||w==='marigold') out.marigold=true;
    if (METALS[w]) { out.metal = METALS[w]; say('Accent',w+' metal',o); return; }
    if (COLORS[w]) { let c=COLORS[w]; if(mod==='pastel') c=mix(c,'#ffffff',.3); if(mod==='dark') c=mix(c,'#000000',.45); out.colors.push(c); say('Colour',(mod?mod+' ':'')+w+(HI_COLORS[w]?' ('+HI_COLORS[w]+')':''),o); mod=null; return; }
    if (SURF_WORDS[w]) { out.surface=SURF_WORDS[w]; say('Surface',w,o); return; }
    if (PROP_WORDS[w]) { out.prop=PROP_WORDS[w]; say('Prop',w,o); return; }
    if (DECOR_WORDS[w]) { out.decor=DECOR_WORDS[w]; say('Decor',w,o); return; }
    if (GOBO_WORDS[w]) { out.gobo=GOBO_WORDS[w]; say('Shadows',w,o); return; }
    if (CAM_WORDS[w]) { out.cam=CAM_WORDS[w]; say('Camera',w,o); return; }
    if (LIGHT_WORDS[w]) { out.light=LIGHT_WORDS[w]; say('Light',w,o); return; }
    if (!STOP.has(w) && !MODS[w] && w.length>2) out.miss.push(orig);
  });
  // theme fills anything the user did not say explicitly
  for (const k of ['surface','prop','light','gobo','decor']) if(!out[k] && theme[k]) out[k]=theme[k];
  if (out.cam==='top' && !out.prop) out.prop='none';
  return {out, theme};
}

/* =================== PROCEDURAL MATERIALS (tileable) =================== */
const N=512;
function hash(x,y,s){let h=(x*374761393+y*668265263+s*1442695041)|0;h=(h^(h>>>13))*1274126177|0;return ((h^(h>>>16))>>>0)/4294967295;}
function vnoise(x,y,p,s){const xi=Math.floor(x),yi=Math.floor(y),xf=x-xi,yf=y-yi;const u=xf*xf*(3-2*xf),v=yf*yf*(3-2*yf);const m=(a)=>((a%p)+p)%p;
  const a=hash(m(xi),m(yi),s),b=hash(m(xi+1),m(yi),s),c=hash(m(xi),m(yi+1),s),d=hash(m(xi+1),m(yi+1),s);return a+(b-a)*u+(c-a)*v+(a-b-c+d)*u*v;}
function fbm(x,y,base,oct,s){let v=0,amp=.5,f=base;for(let i=0;i<oct;i++){v+=amp*vnoise(x*f,y*f,f,s+i);amp*=.5;f*=2;}return v;}
const texCache = {};
function rgb(hex){const n=parseInt(hex.slice(1),16);return [(n>>16)&255,(n>>8)&255,n&255];}
function makeTex(kind, hex){
  const key=kind+hex; if(texCache[key]) return texCache[key];
  const cv=document.createElement('canvas'); cv.width=cv.height=N; const cx=cv.getContext('2d');
  const img=cx.createImageData(N,N), d=img.data, [R,G,B]=rgb(hex);
  const put=(i,k)=>{d[i]=Math.min(255,R*k);d[i+1]=Math.min(255,G*k);d[i+2]=Math.min(255,B*k);d[i+3]=255;};
  for(let y=0;y<N;y++)for(let x=0;x<N;x++){
    const u=x/N,v=y/N,i=(y*N+x)*4; let k=1;
    if(kind==='marble'){const n=fbm(u,v,4,5,1);const t=Math.abs(Math.sin((u*2+v*1+n*3.2)*Math.PI*2));const vein=Math.pow(1-t,14);const vein2=Math.pow(1-Math.abs(Math.sin((u*3-v*2+fbm(u,v,8,4,9)*2)*Math.PI*2)),30);k=1.02-.07*fbm(u,v,16,3,5)-.42*vein-.2*vein2;}
    else if(kind==='wood'){const pl=Math.floor(v*6),pv=v*6-pl,off=hash(pl,7,3);const n=fbm(u+off,v,2,4,3+pl);const r=(pv*9+n*2.2+fbm(u+off,v,64,2,7)*.25);const g=r-Math.floor(r);k=(.8+.12*hash(pl,1,1))+.16*Math.pow(g,3)+.05*fbm(u*4%1,v,32,3,4);if(pv<.012||pv>.988)k*=.55;}
    else if(kind==='concrete'){k=.86+.16*fbm(u,v,8,5,2);if(hash(x,y,3)>.994)k*=.72;}
    else if(kind==='linen'){k=.9+.05*Math.sin(x*Math.PI*.5)+.05*Math.sin(y*Math.PI*.5)+.06*fbm(u,v,32,3,6);}
    else if(kind==='granite'){k=.82+.14*fbm(u,v,12,4,12);const h=hash(x,y,13);if(h>.93)k*=.55;else if(h<.05)k*=1.35;else if(h<.12)k*=1.12;}
    else if(kind==='velvet'){k=.8+.16*fbm(u,v,3,4,14)+.04*fbm(u,v,128,2,15);}
    else if(kind==='grass'){k=.62+.42*fbm(u,v,48,3,16)+(hash(x,y,17)-.5)*.35;}
    else if(kind==='tiles'){const tx=Math.floor(u*4),ty=Math.floor(v*4),fu=u*4-tx,fv=v*4-ty;k=.93+.09*hash(tx,ty,18)+.03*fbm(u,v,24,2,19);if(fu<.025||fv<.025)k=.72;}
    else if(kind==='brick'){const row=Math.floor(v*8),fv=v*8-row,off=(row%2)*.5,bu=(u*4+off),col=Math.floor(bu),fu=bu-col;k=.82+.16*hash(col%4,row,20)+.1*fbm(u,v,32,3,21);if(fv<.08||fu<.04){d[i]=216;d[i+1]=210;d[i+2]=198;d[i+3]=255;continue;}}
    else if(kind==='sand'){k=.9+.07*fbm(u,v,32,4,8)+.025*Math.sin((v*12+fbm(u,v,4,3,2)*3)*Math.PI*2)+(hash(x,y,5)-.5)*.1;}
    else {k=.97+.04*fbm(u,v,16,3,11);}
    put(i,k);
  }
  cx.putImageData(img,0,0);
  if(kind==='terrazzo'){cx.fillStyle=hex;cx.fillRect(0,0,N,N);const pal=['#d9d3c7','#b6a99a','#8a8f8c','#c97b5d','#e8e2d6','#5b5f62'];for(let j=0;j<900;j++){const x=hash(j,1,2)*N,y=hash(j,3,4)*N,s=2+hash(j,5,6)*9;cx.fillStyle=pal[j%pal.length];cx.beginPath();for(let q=0;q<5;q++){const a=q/5*Math.PI*2+hash(j,q,7);const rr=s*(.6+.5*hash(j,q,8));const px=x+Math.cos(a)*rr,py=y+Math.sin(a)*rr;q?cx.lineTo(px,py):cx.moveTo(px,py);}cx.fill();}}
  const t=new THREE.CanvasTexture(cv); t.wrapS=t.wrapT=THREE.RepeatWrapping; t.encoding=THREE.sRGBEncoding; t.anisotropy=8;
  texCache[key]=t; return t;
}
const ROUGH={marble:.22,wood:.62,concrete:.92,granite:.32,terrazzo:.55,tiles:.28,linen:.95,velvet:1,sand:.98,grass:1,brick:.92,paper:.9};
const DEFAULT_MAIN={marble:'#f2f0ec',wood:'#b8865a',concrete:'#b9b7b2',granite:'#6a6866',terrazzo:'#efe9df',tiles:'#e9eef0',linen:'#e9e1d3',velvet:'#2c3a63',sand:'#e2cda7',grass:'#5f8f45',brick:'#b5593c',paper:'#efeeea'};


let glowA, glowB, flameMat, clayMat, goboTex, canvas, wrap, renderer, scene, camera, world, hemi, key, fill, neonA, neonB, sweep, table, wall, backMat, tableMat, propMat, accentMat, propGroup, decorGroup, prodMat, prod, contact, goboMat, gobo, goboTexs, prodTex=null, prodAspect=1, running=true, ready=false, contact2, prodFoot={c:.5,w:1}, prodBase={x:0,z:0}, prodShift=0;
const S={surface:'marble',prop:'cylinder',light:'morning',gobo:'leaves',cam:'front',decor:'none',back:'#ece7df',main:'#f2f0ec',accent:'#d4af37',metal:true,marigold:false};
let yaw=0,pitch=0,tYaw=0,tPitch=0;let spin=false;
function setup(){
renderer=new THREE.WebGLRenderer({canvas,antialias:true,preserveDrawingBuffer:true,alpha:false});
renderer.setPixelRatio(Math.min(devicePixelRatio,2));
renderer.shadowMap.enabled=true; renderer.shadowMap.type=THREE.PCFSoftShadowMap;
renderer.outputEncoding=THREE.sRGBEncoding; renderer.toneMapping=THREE.ACESFilmicToneMapping; renderer.toneMappingExposure=1.05;
renderer.physicallyCorrectLights=false;
scene=new THREE.Scene();
camera=new THREE.PerspectiveCamera(32,1,.1,200);
world=new THREE.Group(); scene.add(world);

hemi=new THREE.HemisphereLight(0xffffff,0x888888,.55); scene.add(hemi);
key=new THREE.DirectionalLight(0xffffff,1.6); key.castShadow=true; key.shadow.mapSize.set(2048,2048);
Object.assign(key.shadow.camera,{left:-9,right:9,top:9,bottom:-9,near:.5,far:60}); key.shadow.bias=-0.0004; key.shadow.normalBias=.02; key.shadow.radius=4;
scene.add(key); scene.add(key.target);
fill=new THREE.DirectionalLight(0xffffff,.35); scene.add(fill);
neonA=new THREE.PointLight(0xff3fa4,0,18), neonB=new THREE.PointLight(0x2ee6ff,0,18); scene.add(neonA,neonB);
glowA=new THREE.PointLight(0xffa040,0,6,2), glowB=new THREE.PointLight(0xffa040,0,6,2); scene.add(glowA,glowB);

// sweep backdrop (floor curving into wall)
function sweepGeo(){const W=40,R=2.4,pts=[];for(let z=10;z>-1;z-=.5)pts.push([z,0]);for(let i=0;i<=24;i++){const t=i/24*Math.PI/2;pts.push([-1-R*Math.sin(t),R-R*Math.cos(t)]);}for(let y=R+.5;y<=16;y+=.5)pts.push([-1-R,y]);
  const pos=[],uv=[],idx=[];let L=0;pts.forEach((p,i)=>{if(i)L+=Math.hypot(p[0]-pts[i-1][0],p[1]-pts[i-1][1]);for(const x of[-W/2,W/2]){pos.push(x,p[1],p[0]);uv.push((x+W/2)/4,L/4);}});
  for(let i=0;i<pts.length-1;i++){const a=i*2,b=a+1,c=a+2,d=a+3;idx.push(a,b,c,b,d,c);}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.setIndex(idx);g.computeVertexNormals();return g;}
backMat=new THREE.MeshStandardMaterial({color:0xffffff,roughness:.95});
sweep=new THREE.Mesh(sweepGeo(),backMat); sweep.receiveShadow=true;
// tabletop mode: surface floor + flat wall
tableMat=new THREE.MeshStandardMaterial({roughness:.5});
table=new THREE.Mesh(new THREE.PlaneGeometry(40,12),tableMat); table.rotation.x=-Math.PI/2; table.position.set(0,0,3); table.receiveShadow=true;
wall=new THREE.Mesh(new THREE.PlaneGeometry(40,20),backMat); wall.position.set(0,10,-3); wall.receiveShadow=true;
world.add(sweep,table,wall);

propMat=new THREE.MeshStandardMaterial({roughness:.4});
accentMat=new THREE.MeshStandardMaterial({roughness:.3,metalness:.0});
propGroup=new THREE.Group(), decorGroup=new THREE.Group(); world.add(propGroup,decorGroup);
clayMat=new THREE.MeshStandardMaterial({color:0xa4502c,roughness:.85}); flameMat=new THREE.MeshBasicMaterial({color:0xffb347,toneMapped:false});

// product card
prodTex=null, prodAspect=1;
prodMat=new THREE.MeshLambertMaterial({transparent:true,alphaTest:.02,side:THREE.DoubleSide,color:0xffffff,emissive:0xffffff,toneMapped:false});
prod=new THREE.Mesh(new THREE.PlaneGeometry(1,1),prodMat); prod.castShadow=true; prod.receiveShadow=true;
prod.customDepthMaterial=new THREE.MeshDepthMaterial({depthPacking:THREE.RGBADepthPacking,alphaTest:.5});
world.add(prod);
// contact shadow
// two layers: a wide soft shadow and a tight dark one where the product touches the surface
const shadowMesh=(stops)=>{const cs=document.createElement('canvas');cs.width=cs.height=256;const g=cs.getContext('2d');const r=g.createRadialGradient(128,128,0,128,128,128);stops.forEach(([o,a])=>r.addColorStop(o,'rgba(0,0,0,'+a+')'));g.fillStyle=r;g.fillRect(0,0,256,256);
  const m=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(cs),transparent:true,depthWrite:false,toneMapped:false,polygonOffset:true,polygonOffsetFactor:-2}));m.rotation.x=-Math.PI/2;m.renderOrder=1;world.add(m);return m;};
contact=shadowMesh([[0,.5],[.45,.26],[.75,.08],[1,0]]);
contact2=shadowMesh([[0,.78],[.35,.5],[.7,.12],[1,0]]);

// gobo (shadow pattern) - invisible card in the light path that only casts shadow
goboTex=function(kind){const cv=document.createElement('canvas');cv.width=cv.height=512;const g=cv.getContext('2d');g.clearRect(0,0,512,512);g.fillStyle='#000';
  if(kind==='window'){g.fillRect(0,0,512,512);g.globalCompositeOperation='destination-out';for(let i=0;i<2;i++)for(let j=0;j<2;j++)g.fillRect(70+i*190,60+j*200,170,180);}
  if(kind==='blinds'){for(let y=0;y<512;y+=38)g.fillRect(0,y,512,20);}
  if(kind==='jaali'){g.fillRect(0,0,512,512);g.globalCompositeOperation='destination-out';const c=40;for(let y=0;y<512;y+=c)for(let x=0;x<512;x+=c){const cx=x+c/2,cy=y+c/2;for(const[a,b]of[[0,-1],[1,0],[0,1],[-1,0]]){g.beginPath();g.arc(cx+a*c*.18,cy+b*c*.18,c*.17,0,Math.PI*2);g.fill();}}}
  if(kind==='leaves'){for(let j=0;j<46;j++){const x=hash(j,1,9)*512,y=hash(j,2,9)*512,a=hash(j,3,9)*Math.PI*2,l=50+hash(j,4,9)*80;g.save();g.translate(x,y);g.rotate(a);g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(l*.5,-l*.28,l,0);g.quadraticCurveTo(l*.5,l*.28,0,0);g.fill();g.fillRect(-l*.6,-2,l*.6,4);g.restore();}}
  const t=new THREE.CanvasTexture(cv);return t;}
goboMat=new THREE.MeshBasicMaterial({colorWrite:false,depthWrite:false,transparent:true});
gobo=new THREE.Mesh(new THREE.PlaneGeometry(14,14),goboMat); gobo.castShadow=true; scene.add(gobo);
goboTexs={};
}
function buildProp(){
  propGroup.clear(); let top=0;
  const add=(geo,y,x=0,z=0)=>{const m=new THREE.Mesh(geo,propMat);m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;propGroup.add(m);return m;};
  if(S.cam==='top'){return 0;}
  if(S.prop==='cylinder'){add(new THREE.CylinderGeometry(1.35,1.35,.7,96),.35);top=.7;
    if(S.metal){const ring=new THREE.Mesh(new THREE.TorusGeometry(1.35,.035,16,120),accentMat);ring.rotation.x=Math.PI/2;ring.position.y=.7;ring.castShadow=true;propGroup.add(ring);}}
  if(S.prop==='cube'){add(new THREE.BoxGeometry(2.3,1,2.3),.5);top=1;}
  if(S.prop==='hexagon'){add(new THREE.CylinderGeometry(1.45,1.45,.7,6),.35);top=.7;
    if(S.metal){const ring=new THREE.Mesh(new THREE.TorusGeometry(1.45,.035,8,6),accentMat);ring.rotation.x=Math.PI/2;ring.rotation.z=Math.PI/6;ring.position.y=.7;propGroup.add(ring);}}
  if(S.prop==='pillar'){add(new THREE.CylinderGeometry(.95,.95,1.6,96),.8);top=1.6;
    if(S.metal){const ring=new THREE.Mesh(new THREE.TorusGeometry(.95,.03,16,120),accentMat);ring.rotation.x=Math.PI/2;ring.position.y=1.6;propGroup.add(ring);}}
  if(S.prop==='tray'){const m=add(new THREE.CylinderGeometry(1.75,1.6,.1,96),.05);top=.1;
    const rim=new THREE.Mesh(new THREE.TorusGeometry(1.72,.06,16,120),S.metal?accentMat:propMat);rim.rotation.x=Math.PI/2;rim.position.y=.1;rim.castShadow=true;propGroup.add(rim);}
  if(S.prop==='slab'){add(new THREE.BoxGeometry(4.6,.5,1.7),.25);top=.5;}
  if(S.prop==='steps'){add(new THREE.CylinderGeometry(1.7,1.7,.35,96),.175);add(new THREE.CylinderGeometry(1.25,1.25,.35,96),.525);top=.7;}
  if(S.prop==='arch'){add(new THREE.CylinderGeometry(1.2,1.2,.45,96),.225);top=.45;
    const arch=new THREE.Mesh(new THREE.TorusGeometry(1.75,.28,24,80,Math.PI),propMat);arch.position.set(0,2.6,-1.3);arch.castShadow=arch.receiveShadow=true;propGroup.add(arch);
    for(const x of[-1.75,1.75]){const leg=new THREE.Mesh(new THREE.BoxGeometry(.56,2.6,.56),propMat);leg.position.set(x,1.3,-1.3);leg.castShadow=leg.receiveShadow=true;propGroup.add(leg);}}
  return top;
}
function buildDecor(top){
  decorGroup.clear(); glowA.intensity=glowB.intensity=0;
  if(S.decor==='none')return;
  const flat=S.prop==='none'||S.cam==='top';
  const r0=flat?1.8:(S.prop==='steps'||S.prop==='tray'?2.1:(S.prop==='slab'?2.7:1.9));
  const addM=(geo,mat,x,y,z)=>{const m=new THREE.Mesh(geo,mat);m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;decorGroup.add(m);return m;};
  // scattered small things (petals, confetti, leaves) go in a loose ring on the floor around the product
  const scatter=(n,fn)=>{for(let i=0;i<n;i++){const a=hash(i,11,5)*Math.PI*2,rr=r0*.85+hash(i,12,5)*1.9;const x=Math.cos(a)*rr*1.25,z=Math.sin(a)*rr*.8+.5;if(z<-2.2)continue;fn(i,x,z,a);}};
  if(S.decor==='spheres'||S.decor==='pebbles'||S.decor==='cubes'||S.decor==='diyas'){
    const spots=[[-1.5,.35],[1.6,.55],[-1.2,-.9],[1.3,-.85],[2.3,-.1]];
    spots.forEach(([dx,dz],i)=>{
      const ang=Math.atan2(dz,dx), x=Math.cos(ang)*r0+dx*.3, z=Math.sin(ang)*r0*.7+dz*.4;
      if(S.decor==='spheres'){const r=.22+hash(i,1,4)*.3;addM(new THREE.SphereGeometry(r,48,32),accentMat,x,r,z);}
      else if(S.decor==='pebbles'){const r=.18+hash(i,2,4)*.2;const m=addM(new THREE.SphereGeometry(r,32,24),propMat,x,r*.55,z);m.scale.set(1.3,.55,1);}
      else if(S.decor==='cubes'){const r=.22+hash(i,3,4)*.22;const m=addM(new THREE.BoxGeometry(r*2,r*2,r*2),i%2?accentMat:propMat,x,r,z);m.rotation.y=hash(i,4,4)*1.5;}
      else if(i<4){ // diyas: clay lamp + flame + warm glow
        const prof=[];for(let q=0;q<=10;q++){const t=q/10;prof.push(new THREE.Vector2(.08+.3*Math.sin(t*Math.PI/2),.16*(1-Math.cos(t*Math.PI/2))));}
        const lamp=addM(new THREE.LatheGeometry(prof,40),clayMat,x,0,z);lamp.scale.set(1,1,1);
        const fl=new THREE.Mesh(new THREE.ConeGeometry(.055,.2,16),flameMat);fl.position.set(x+.05,.25,z);decorGroup.add(fl);
        const core=new THREE.Mesh(new THREE.SphereGeometry(.05,12,10),flameMat);core.position.set(x+.05,.18,z);decorGroup.add(core);
        if(i===0){glowA.position.set(x,.5,z);glowA.intensity=1.6;} if(i===1){glowB.position.set(x,.5,z);glowB.intensity=1.6;}
      }
    });
  }
  if(S.decor==='petals'){
    const pal=S.marigold?['#f59e0b','#fbbf24','#f97316','#fde047']:[S.accent==='#d4af37'?'#c8323a':S.accent,'#e8475f','#f3a3b5','#b91c3c'];
    const mats=pal.map(c=>new THREE.MeshStandardMaterial({color:c,roughness:.6,side:THREE.DoubleSide}));
    const geo=new THREE.SphereGeometry(.13,16,10);
    scatter(46,(i,x,z)=>{const m=addM(geo,mats[i%mats.length],x,.03,z);m.scale.set(1,.16,.7);m.rotation.y=hash(i,13,5)*6;});
  }
  if(S.decor==='confetti'){
    const pal=['#ff3d7f','#ffd23f','#3ddc97','#3d8bff','#b15cff','#ff8a3d'];
    const mats=pal.map(c=>new THREE.MeshStandardMaterial({color:c,roughness:.5,side:THREE.DoubleSide}));
    const geo=new THREE.BoxGeometry(.16,.02,.08);
    scatter(80,(i,x,z)=>{const m=addM(geo,mats[i%mats.length],x,.012,z);m.rotation.y=hash(i,14,5)*6;});
    // a few powder heaps of colour (Holi gulal)
    [[-2.2,.9],[2.3,.7],[-1.6,-1.2]].forEach(([x,z],i)=>{const m=addM(new THREE.SphereGeometry(.35,32,16,0,Math.PI*2,0,Math.PI/2),mats[i*2],x,0,z);m.scale.set(1,.45,1);});
  }
  if(S.decor==='leaves'){
    const mat=new THREE.MeshStandardMaterial({color:'#2a5e33',roughness:.8,side:THREE.DoubleSide});
    const geo=new THREE.SphereGeometry(.3,24,12);
    scatter(12,(i,x,z,a)=>{const m=addM(geo,mat,x,.03,z);m.scale.set(1.7,.1,.6);m.rotation.y=a+hash(i,15,5);});
  }
}
const LIGHTSET={
  studio:{c:0xffffff,i:1.45,pos:[-4,8,6],h:.62,hc:[0xffffff,0x9a9a9a],exp:1.05,fill:.4,pe:[0xffffff,0.56],pl:0.24},
  morning:{c:0xffe2bf,i:1.7,pos:[-8,5.5,4],h:.5,hc:[0xdfe9ff,0x8f857a],exp:1.05,fill:.25,pe:[0xfff2e4,0.5],pl:0.27},
  noon:{c:0xfff8ee,i:2.1,pos:[1.5,11,3.5],h:.55,hc:[0xcfe6ff,0xa08f78],exp:1.02,fill:.25,pe:[0xffffff,0.52],pl:0.22},
  sunset:{c:0xff9f5c,i:2.0,pos:[-9,3,2.5],h:.38,hc:[0xffc9a0,0x5d4a5a],exp:1.0,fill:.15,pe:[0xffd9bd,0.46],pl:0.3},
  candle:{c:0xffb46b,i:1.5,pos:[-5,4,4],h:.32,hc:[0xffd2a0,0x3a2a22],exp:1.0,fill:.14,pe:[0xffe2c4,0.44],pl:0.3},
  cool:{c:0xdfe8ff,i:1.6,pos:[-6,7,5],h:.55,hc:[0xbcd0ff,0x6a7088],exp:1.05,fill:.3,pe:[0xf0f4ff,0.5],pl:0.26},
  dramatic:{c:0xfff1e0,i:2.6,pos:[-6,7,2.5],h:.3,hc:[0xffffff,0x3a3a3a],exp:1.0,fill:.3,pe:[0xfff2e8,0.36],pl:0.3},
  neon:{c:0xb49cff,i:.9,pos:[-4,8,6],h:.3,hc:[0x6b4cff,0x1a1a33],exp:1.05,fill:.1,pe:[0xd4c6ff,0.42],pl:0.5}
};
function build(){
  const lift=h=>{const [r,g,b]=rgb(h);const l=(.2126*r+.7152*g+.0722*b)/255;return l<.16?mix(h,'#ffffff',.16-l+.05):h;};
  S.back=lift(S.back); S.main=lift(S.main);
  const flat=S.surface==='paper';
  const hasProp=S.prop!=='none'&&S.cam!=='top';
  const surfTex=makeTex(S.surface,S.main);
  sweep.visible=flat; table.visible=!flat; wall.visible=!flat;
  backMat.map=makeTex('paper',(flat&&!hasProp&&S.main!==DEFAULT_MAIN.paper)?S.main:S.back); backMat.map.repeat.set(1,1); backMat.needsUpdate=true;
  if(!flat){
    if(hasProp){tableMat.map=makeTex('paper',mix(S.back,'#000000',.06));tableMat.roughness=.85;}
    else{tableMat.map=surfTex;tableMat.roughness=ROUGH[S.surface];}
    tableMat.map.repeat.set(8,2.4); tableMat.needsUpdate=true;
  }
  // a named surface goes on the podium when there is one, otherwise on the floor
  if(hasProp){propMat.map=surfTex;propMat.roughness=ROUGH[S.surface];surfTex.repeat.set(1.5,1.5);}
  else{propMat.map=null;}
  propMat.needsUpdate=true;
  accentMat.color.set(S.accent); accentMat.metalness=S.metal?.9:0; accentMat.roughness=S.metal?.25:.35;

  const top=buildProp(); buildDecor(top);

  // lights
  const L=LIGHTSET[S.light]; key.color.setHex(L.c); key.intensity=L.i; key.position.set(...L.pos); key.target.position.set(0,.8,0);
  hemi.intensity=L.h; hemi.color.setHex(L.hc[0]); hemi.groundColor.setHex(L.hc[1]); fill.intensity=L.fill; fill.position.set(6,4,8);
  renderer.toneMappingExposure=L.exp;
  prodMat.emissive.setHex(L.pe[0]); prodMat.emissiveIntensity=L.pe[1]; prodMat.color.setScalar(L.pl);
  neonA.intensity=S.light==='neon'?2.4:0; neonB.intensity=S.light==='neon'?2.4:0; neonA.position.set(-3.5,2.6,2.5); neonB.position.set(3.5,2.2,2);
  scene.background=null;

  // gobo
  if(S.gobo==='none'){gobo.visible=false;}else{gobo.visible=true;const t=goboTexs[S.gobo]||(goboTexs[S.gobo]=goboTex(S.gobo));
    gobo.customDepthMaterial=new THREE.MeshDepthMaterial({depthPacking:THREE.RGBADepthPacking,alphaTest:.5,map:t}); const dir=new THREE.Vector3(...L.pos).normalize(); gobo.position.copy(dir.multiplyScalar(7)).add(new THREE.Vector3(0,.8,0)); gobo.lookAt(0,.8,0);}

  placeProduct(top);
  setCamera(top);
}
// how far in front of the podium centre the product stands, so it sits on the near part of the top
const PROP_FRONT={cylinder:1.35,hexagon:1.25,cube:1.15,steps:1.25,pillar:.95,tray:1.5,slab:.85,arch:1.2,none:0};
function placeProduct(top){
  if(!prodTex)return;
  prodMat.map=prodTex; prodMat.emissiveMap=prodTex; prodMat.needsUpdate=true; prod.customDepthMaterial.map=prodTex; prod.customDepthMaterial.alphaMap=null; prod.customDepthMaterial.needsUpdate=true;
  const k=S.k||1; let h=(S.cam==='top'?2.8:(S.prop==='none'?2.7:2.3))*k, w=h*prodAspect; const maxW=(S.cam==='top'?3.4:3.2)*k; if(w>maxW){w=maxW;h=w/prodAspect;}
  prod.scale.set(w,h,1);
  const foot=Math.max(.25,prodFoot.w)*w;
  if(S.cam==='top'){prod.rotation.set(-Math.PI/2,0,0);prod.position.set(0,.12,0);prodBase.x=0;prodBase.z=0;prodShift=0;contact.visible=contact2.visible=false;return;}
  prod.rotation.set(0,0,0);
  const front=S.prop==='none'?.35:PROP_FRONT[S.prop]*.38;
  prodBase.x=0; prodBase.z=front; prodShift=(.5-prodFoot.c)*w;
  // sink the card very slightly so the lowest pixels meet the surface instead of hovering above it
  prod.position.set(0,top+h/2-h*.006,front);
  contact.visible=contact2.visible=true;
  contact.scale.set(foot*1.3,Math.max(.35,foot*.42),1); contact.position.set(0,top+.006,front+.02);
  contact2.scale.set(foot*.95,Math.max(.14,foot*.16),1); contact2.position.set(0,top+.008,front+.02);
}
function setCamera(top=0){
  const dy=S.cam==='top'?0:Math.max(0,top-.7)*.85, dz=S.prop==='slab'?.6:0;
  const views={front:{p:[0,2.35+dy,8.6+dz],t:[0,1.45+dy,0]},angle:{p:[4.8,3.0+dy,7.4+dz],t:[0,1.4+dy,0]},low:{p:[0,.8+dy,8.2+dz],t:[0,1.75+dy,0]},top:{p:[0,11,.001],t:[0,0,0]}};
  camera.userData.view=views[S.cam];
}

function resize(){if(!wrap)return;const r=wrap.getBoundingClientRect();if(!r.width)return;renderer.setSize(r.width,r.height,false);camera.aspect=r.width/r.height;camera.zoom=Math.min(1,camera.aspect/.95);camera.updateProjectionMatrix();}
function frame(){
  requestAnimationFrame(frame);
  if(!running||document.hidden)return;
  if(spin)tYaw=Math.sin(performance.now()/2600)*.6;
  yaw+=(tYaw-yaw)*.12; pitch+=(tPitch-pitch)*.12;
  const v=camera.userData.view; if(v){const t=new THREE.Vector3(...v.t);const p=new THREE.Vector3(...v.p).sub(t);
    if(S.cam!=='top'){p.applyAxisAngle(new THREE.Vector3(0,1,0),yaw);const side=new THREE.Vector3().crossVectors(p,new THREE.Vector3(0,1,0)).normalize();p.applyAxisAngle(side,pitch);}
    camera.position.copy(t).add(p);camera.lookAt(t);
    if(S.cam==='top')camera.up.set(0,0,-1);else camera.up.set(0,1,0);
    if(S.cam!=='top'){const ry=Math.atan2(camera.position.x-prodBase.x,camera.position.z-prodBase.z);prod.rotation.y=ry;prod.position.x=prodBase.x+prodShift*Math.cos(ry);prod.position.z=prodBase.z-prodShift*Math.sin(ry);}}
  renderer.render(scene,camera);
}
function applyPrompt(text){
  const {out,theme}=readPrompt(text||'');
  const next={surface:'paper',prop:'none',light:'studio',gobo:'none',cam:'front',decor:'none'};
  for(const k of Object.keys(next)) if(out[k]) next[k]=out[k];
  Object.assign(S,next);
  S.main=DEFAULT_MAIN[S.surface]; S.back=S.surface==='paper'?'#efeeea':'#ece7df'; S.accent='#d4af37';
  if(theme.back)S.back=COLORS[theme.back]; if(theme.main)S.main=COLORS[theme.main]; if(theme.accent)S.accent=COLORS[theme.accent]||METALS[theme.accent];
  // colours: 1 colour -> backdrop (or surface if a surface was named and no prop); 2 colours -> backdrop + surface; 3rd -> decor
  const c=out.colors;
  if(c.length===1){ if(out.surface && S.prop==='none'){S.main=mix(c[0],DEFAULT_MAIN[S.surface],.25);} else {S.back=c[0]; if(!out.surface) S.main=mix(c[0],'#ffffff',.12); else if(S.prop!=='none') S.main=mix(c[0],DEFAULT_MAIN[S.surface],.2);} S.accent=theme.accent?S.accent:mix(c[0],'#000000',.15);}
  if(c.length>=2){S.back=c[0];S.main=c[1];S.accent=c[2]||mix(c[1],'#000000',.2);}
  if(out.metal){S.accent=out.metal; if(c.length===0&&!theme.back){S.back='#2b2d31';S.main='#2b2d31';}}
  S.metal=!!out.metal||S.accent==='#d4af37';
  S.marigold=out.marigold;
  if(S.light==='neon' && c.length===0){S.back='#15132b';S.main='#2a2650';}
  if(S.light==='dramatic' && c.length===0 && !theme.back){S.back='#2a2725';}
  if(S.light==='candle' && c.length===0 && !theme.back){S.back='#3a2620';}
  if(ready)build();
  return out;
}
function makeSampleProduct(){
  const W=760,H=1240,gl=document.createElement('canvas');gl.width=W;gl.height=H;
  const r=new THREE.WebGLRenderer({canvas:gl,alpha:true,antialias:true,preserveDrawingBuffer:true});
  r.setPixelRatio(1);r.setSize(W,H,false);r.outputEncoding=THREE.sRGBEncoding;r.toneMapping=THREE.ACESFilmicToneMapping;r.setClearColor(0x000000,0);
  const sc=new THREE.Scene(),cam=new THREE.PerspectiveCamera(20,W/H,.1,50);cam.position.set(0,1.25,9.2);cam.lookAt(0,1.2,0);
  sc.add(new THREE.HemisphereLight(0xffffff,0x8a8278,.85));
  const k=new THREE.DirectionalLight(0xffffff,1.25);k.position.set(-3,4,5);sc.add(k);
  const rim=new THREE.DirectionalLight(0xffffff,.9);rim.position.set(4,2.5,-3);sc.add(rim);
  const f=new THREE.DirectionalLight(0xfff4e8,.45);f.position.set(4,1,5);sc.add(f);
  const R=.62,Hb=1.75,prof=[new THREE.Vector2(0,0)];
  for(let i=0;i<=8;i++){const a=i/8*Math.PI/2;prof.push(new THREE.Vector2(R-.12+Math.sin(a)*.12,.12-Math.cos(a)*.12));}
  for(let i=0;i<=12;i++){const a=i/12*Math.PI/2;prof.push(new THREE.Vector2(.2+(R-.2)*Math.cos(a),Hb-.25+.3*Math.sin(a)));}
  prof.push(new THREE.Vector2(.2,Hb+.12),new THREE.Vector2(0,Hb+.12));
  const body=new THREE.Mesh(new THREE.LatheGeometry(prof,96),new THREE.MeshPhysicalMaterial({color:0xd9b48c,roughness:.28,clearcoat:1,clearcoatRoughness:.12}));sc.add(body);
  const gold=new THREE.MeshStandardMaterial({color:0xc9a46a,metalness:.95,roughness:.28});
  const collar=new THREE.Mesh(new THREE.CylinderGeometry(.27,.27,.16,64),gold);collar.position.y=Hb+.2;sc.add(collar);
  const white=new THREE.MeshPhysicalMaterial({color:0xf4f1ec,roughness:.35,clearcoat:.6});
  const head=new THREE.Mesh(new THREE.CylinderGeometry(.19,.23,.34,64),white);head.position.y=Hb+.45;sc.add(head);
  const nozzle=new THREE.Mesh(new THREE.BoxGeometry(.5,.12,.17),white);nozzle.position.set(.2,Hb+.67,0);sc.add(nozzle);
  const lc=document.createElement('canvas');lc.width=1024;lc.height=560;const g=lc.getContext('2d');
  g.fillStyle='#f6f1e8';g.fillRect(0,0,1024,560);g.fillStyle='#3b2f26';g.textAlign='center';
  g.font='600 150px Georgia, serif';g.fillText('SOLENE',512,250);g.fillRect(392,300,240,3);
  g.font='600 46px Helvetica, Arial, sans-serif';g.fillText('HYDRATING  SERUM',512,385);g.font='38px Helvetica, Arial, sans-serif';g.fillStyle='#7a6a5b';g.fillText('30 ml · 1.0 fl oz',512,460);
  const lt=new THREE.CanvasTexture(lc);lt.encoding=THREE.sRGBEncoding;lt.anisotropy=8;
  const label=new THREE.Mesh(new THREE.CylinderGeometry(R+.004,R+.004,.95,96,1,true,-1.05,2.1),new THREE.MeshStandardMaterial({map:lt,roughness:.6}));label.position.y=.82;sc.add(label);
  r.render(sc,cam);
  const out=document.createElement('canvas');out.width=W;out.height=H;out.getContext('2d').drawImage(gl,0,0);
  r.dispose();r.forceContextLoss&&r.forceContextLoss();
  return out;
}

function setProduct(cv){
  const g=cv.getContext('2d',{willReadFrequently:true}),W=cv.width,H=cv.height,d=g.getImageData(0,0,W,H).data;let x0=W,y0=H,x1=0,y1=0;
  for(let y=0;y<H;y+=2)for(let x=0;x<W;x+=2)if(d[(y*W+x)*4+3]>24){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y;}
  if(x1<=x0||y1<=y0)return false;
  const out=document.createElement('canvas');out.width=x1-x0+2;out.height=y1-y0+2;out.getContext('2d').drawImage(cv,-x0,-y0);
  prodTex&&prodTex.dispose(); prodTex=new THREE.CanvasTexture(out); prodTex.encoding=THREE.sRGBEncoding; prodTex.anisotropy=8;
  const fh=out.height,fw=out.width,fd=out.getContext('2d').getImageData(0,0,fw,fh).data,y0f=Math.floor(fh*.88);let fx0=fw,fx1=-1;
  for(let y=y0f;y<fh;y++)for(let x=0;x<fw;x++)if(fd[(y*fw+x)*4+3]>60){if(x<fx0)fx0=x;if(x>fx1)fx1=x;}
  prodFoot=fx1>fx0?{c:(fx0+fx1)/2/fw,w:(fx1-fx0)/fw}:{c:.5,w:1};
  prodAspect=out.width/out.height; if(ready)build(); return true;
}
function init(c,w){
  canvas=c; wrap=w; setup(); ready=true;
  new ResizeObserver(resize).observe(wrap); resize();
  let drag=null;
  canvas.addEventListener('pointerdown',e=>{spin=false;drag=[e.clientX,e.clientY,tYaw,tPitch];canvas.setPointerCapture(e.pointerId);});
  canvas.addEventListener('pointermove',e=>{if(!drag)return;tYaw=Math.max(-.6,Math.min(.6,drag[2]-(e.clientX-drag[0])/400));tPitch=Math.max(-.25,Math.min(.35,drag[3]+(e.clientY-drag[1])/500));});
  canvas.addEventListener('pointerup',()=>{drag=null;});
  build(); requestAnimationFrame(frame);
}
function set(k,v){S[k]=v;if(k==='surface')S.main=DEFAULT_MAIN[v];if(k==='main'||k==='back'){}build();}
function toBlob(size){return new Promise(res=>{const pr=renderer.getPixelRatio();renderer.setPixelRatio(1);renderer.setSize(size,size,false);camera.aspect=1;camera.zoom=1;camera.updateProjectionMatrix();yaw=tYaw;pitch=tPitch;
  const v=camera.userData.view;if(v){const t=new THREE.Vector3(...v.t);const p=new THREE.Vector3(...v.p).sub(t);if(S.cam!=='top'){p.applyAxisAngle(new THREE.Vector3(0,1,0),yaw);}camera.position.copy(t).add(p);camera.lookAt(t);}
  renderer.render(scene,camera);canvas.toBlob(b=>{renderer.setPixelRatio(pr);resize();res(b);},'image/png');});}
return {read:readPrompt,init,setProduct,applyPrompt,set,state:S,toBlob,sampleProduct:makeSampleProduct,pause:v=>{running=!v;},spin:v=>{spin=!!v;},dispose:()=>{running=false;renderer.dispose();renderer.forceContextLoss&&renderer.forceContextLoss();},
  options:{surface:SURFACES,prop:PROPS,light:LIGHTS,gobo:GOBOS,cam:CAMS,decor:DECORS}};
};
window.Studio = window.createStudio();
