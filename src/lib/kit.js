/* Shared look for every scene: colours, lettering, flowers, logo, background.
   Load after lib/logo.js; the page needs #bg and #grain. */
const Q = new URLSearchParams(location.search);
const C = {                                          // sampled from the Chithram logo
  red:'#C70301', deep:'#A90201', wine:'#6E0706',
  blush:'#F2CFC5', paper:'#F8E2D9', card:'#FDF1EA',
};

/* ───────────── HELPERS ───────────── */
const $ = id => document.getElementById(id);
let _s = 7; const rnd = () => (_s = (_s*16807)%2147483647)/2147483647;
const R = (a,b) => a+(b-a)*rnd();
const T = (x,y,r=0,sx=1,sy=sx) => `translate(${x} ${y}) rotate(${r}) scale(${sx} ${sy})`;

/* Hand-cut alphabet, drawn to match the CHITHRAM wordmark: [width, stroke path], 100 tall */
const G = {
  A:[86,'M9 100L37 11H49L77 100M19 70H67'],
  '^':[104,'M52 25L93 89H11ZM29 61H75M52 25V8C70 4 69 -21 51 -20C41 -19 36 -12 38 -4'], // hanger A
  B:[72,'M11 11H44Q59 11 59 25V36Q59 50 44 50H11M44 50Q61 50 61 65V74Q61 89 45 89H11M11 0V100'],
  C:[71,'M71 11H31Q11 11 11 31V69Q11 89 31 89H71'],
  D:[74,'M11 11H40Q63 11 63 34V66Q63 89 40 89H11M11 0V100'],
  E:[64,'M64 11H11V89H64M11 50H57'], F:[62,'M62 11H11V100M11 53H55'],
  G:[74,'M70 11H31Q11 11 11 31V69Q11 89 31 89H63V52H40'],
  H:[73,'M11 0V100M62 0V100M11 51H62'], I:[22,'M11 0V100'],
  J:[60,'M49 0V70Q49 89 31 89H4'], K:[74,'M11 0V100M64 -1L20 54M33 40L66 101'],
  L:[60,'M11 0V89H60'], M:[92,'M11 100V13H16L46 64L76 13H81V100'],
  N:[76,'M11 100V12H17L59 88H65V0'], O:[74,'M31 11H43Q63 11 63 31V69Q63 89 43 89H31Q11 89 11 69V31Q11 11 31 11Z'],
  P:[70,'M11 100V11H43Q59 11 59 27V42Q59 58 43 58H11'], Q:[76,'M31 11H43Q63 11 63 31V69Q63 89 43 89H31Q11 89 11 69V31Q11 11 31 11ZM44 66L70 102'],
  R:[73,'M11 100V11H44Q60 11 60 27V41Q60 57 44 57H11M39 57L63 101'],
  S:[70,'M66 11H29Q11 11 11 27V34Q11 50 29 50H42Q59 50 59 66V73Q59 89 41 89H4'],
  T:[76,'M0 11H76M38 11V100'], U:[74,'M11 0V69Q11 89 31 89H43Q63 89 63 69V0'],
  V:[82,'M9 0L41 88L73 0'], W:[108,'M9 0L30 88L54 24L78 88L99 0'], X:[78,'M8 0L70 100M70 0L8 100'],
  Y:[78,'M8 0L39 52L70 0M39 52V100'], Z:[68,'M2 11H58L10 89H68'],
  0:[70,'M29 11H41Q59 11 59 29V71Q59 89 41 89H29Q11 89 11 71V29Q11 11 29 11Z'], 1:[40,'M4 20L26 8V100'],
  2:[68,'M4 11H40Q57 11 57 27V36Q57 48 45 55L13 76V89H66'], 3:[68,'M4 11H40Q57 11 57 27V34Q57 49 40 49H22M40 49Q57 49 57 66V73Q57 89 40 89H4'],
  4:[74,'M42 0L11 66H74M54 38V100'], 5:[68,'M62 11H13V45H40Q57 45 57 62V72Q57 89 40 89H4'],
  6:[70,'M60 11H30Q11 11 11 31V71Q11 89 29 89H41Q59 89 59 71V62Q59 46 41 46H11'], 7:[66,'M0 11H54L24 100'],
  8:[70,'M29 11H41Q57 11 57 25V35Q57 49 41 49H29Q13 49 13 35V25Q13 11 29 11ZM29 49Q11 49 11 65V73Q11 89 29 89H41Q59 89 59 73V65Q59 49 41 49'],
  9:[70,'M10 89H40Q59 89 59 69V29Q59 11 41 11H29Q11 11 11 29V38Q11 54 29 54H59'], ' ':[34,''],
};
function word(str, {h, color, cx=0, y=0, gap=9, w=22, wob=1, specks=null}){
  const k = h/100, L = [...str.toUpperCase()].filter(c=>G[c]);
  const total = L.reduce((s,c)=>s+G[c][0],0)+gap*(L.length-1);
  let x = -total/2, out='';
  for(const c of L){
    const [cw,d]=G[c];
    out += `<g transform="translate(${x} ${R(-2,2)*wob}) rotate(${R(-1.3,1.3)*wob} ${cw/2} 50)">
      <path d="${d}" fill="none" stroke="${color}" stroke-width="${c==='^'?13:w}" stroke-linejoin="${c==='^'?'round':'miter'}" stroke-miterlimit="3"/></g>`;
    x += cw+gap;
  }
  if(specks) for(let i=0;i<150;i++){            // worn block-print ink
    const cl = Math.floor(R(0,9)), sx = (-.46+cl*.115)*total+R(-9,9)*R(0,1), sy = R(0,100), r = R(.4,1.7)*(rnd()<.12?1.8:1);
    out += `<path d="M${sx-r} ${sy}L${sx} ${sy-r*R(.6,1.4)}L${sx+r*R(.8,1.8)} ${sy}L${sx} ${sy+r}Z" fill="${specks}"/>`;
  }
  return `<g transform="translate(${cx} ${y}) scale(${k})">${out}</g>`;
}

/* Lino-cut flower, after the one in the logo */
function flower(r, fill, cut, n=7){
  let s='';
  for(let i=0;i<n;i++){
    const a = i*360/n+R(-5,5), l = r*R(.9,1.06), w = r*R(.25,.3);
    s += `<g transform="rotate(${a})"><path d="M0 ${-r*.08}C${-w*.7} ${-l*.35} ${-w*1.35} ${-l*.98} 0 ${-l}C${w*1.35} ${-l*.98} ${w*.7} ${-l*.35} 0 ${-r*.08}Z" fill="${fill}"/>
      <path d="M${-w*.3} ${-l*.42}L${-w*.36} ${-l*.74}M${w*.22} ${-l*.5}L${w*.3} ${-l*.68}" stroke="${cut}" stroke-width="${r*.028}" stroke-linecap="round"/></g>`;
  }
  return s+`<circle r="${r*.24}" fill="${fill}"/><ellipse rx="${r*.12}" ry="${r*.135}" fill="${cut}"/>`;
}
const leaf = (x,y,a,l,f,cut) => `<g transform="translate(${x} ${y}) rotate(${a})"><path d="M0 0C${l*.42} ${-l*.2} ${l*.4} ${-l*.75} 0 ${-l}C${-l*.32} ${-l*.7} ${-l*.3} ${-l*.2} 0 0Z" fill="${f}"/><path d="M0 ${-l*.2}L0 ${-l*.72}" stroke="${cut}" stroke-width="${l*.045}"/></g>`;
const logo = (n,w,fill) => { const L=CHITHRAM[n],k=w/L.w; return `<path transform="scale(${k}) translate(${-L.w/2} ${-L.h/2})" d="${L.d}" fill="${fill}" fill-rule="evenodd"/>`; };

/* ───────────── BACKGROUND: red-on-red block-printed check ───────────── */
{
  const S=135; let s='';
  for(let y=0;y<15;y++) for(let x=0;x<8;x++){
    if((x+y)%2) continue;
    s += `<g transform="translate(${x*S+S/2} ${y*S+S/2-25}) rotate(${R(-1,1)})">
      <path d="M${-S/2+R(-3,3)} ${-S/2+R(-3,3)}L${S/2+R(-3,3)} ${-S/2+R(-3,3)}L${S/2+R(-3,3)} ${S/2+R(-3,3)}L${-S/2+R(-3,3)} ${S/2+R(-3,3)}Z" fill="${C.deep}"/>
      <g transform="rotate(${R(0,50)})" opacity=".8">${flower(43,C.red,C.deep)}</g></g>`;
  }
  $('bg').innerHTML = `<defs><filter id="rb" x="0" y="0" width="1080" height="1920" filterUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="3" seed="4"/><feDisplacementMap in="SourceGraphic" scale="9" xChannelSelector="R" yChannelSelector="G"/></filter></defs>
    <rect width="1080" height="1920" fill="${C.red}"/><g filter="url(#rb)">${s}</g>`;
  // paper tooth
  const svg = `<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='1920'><filter id='p' x='0' y='0' width='100%' height='100%'><feTurbulence type='fractalNoise' baseFrequency='.09 .13' numOctaves='4' seed='11'/><feDiffuseLighting lighting-color='#fff' surfaceScale='1.5' diffuseConstant='1.15'><feDistantLight azimuth='50' elevation='58'/></feDiffuseLighting></filter><rect width='100%' height='100%' filter='url(#p)'/></svg>`;
  $('grain').style.backgroundImage = `url("data:image/svg+xml,${encodeURIComponent(svg)}")`;
}

/* ───────────── STOP-MOTION TOOLS ───────────── */
const stitch = (w,c=C.red) => `fill="none" stroke="${c}" stroke-width="${w}" stroke-dasharray="21 12" stroke-linecap="round"`;
const shadow = (x,y,b,o) => `drop-shadow(${x}px ${y}px ${b}px rgba(60,0,0,${o}))`;
// three slightly different cut edges, swapped every other drawing so everything looks hand-held
const rough = [3,8,14].map((s,i)=>`<filter id="r${i}" x="-600" y="-900" width="1200" height="1800" filterUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency=".028" numOctaves="2" seed="${s}"/><feDisplacementMap in="SourceGraphic" scale="7" xChannelSelector="R" yChannelSelector="G"/></filter>`).join('');
// pose sheet lookup: rows are [from frame, …pose]; a pose holds until the next row
const at = (rows,f) => { let r=null; for(const x of rows) if(f>=x[0]) r=x; return r; };
function play(draw, frames, fps){
  if(Q.has('frame')) return draw(+Q.get('frame'));           // used by render.sh
  const fit=()=>{const k=Math.min(innerWidth/1080,innerHeight/1920),s=$('stage').style;s.transform=`scale(${k})`;s.left=(innerWidth-1080*k)/2+'px';s.top=(innerHeight-1920*k)/2+'px';};
  addEventListener('resize',fit); fit();
  let t0=performance.now();
  const loop=n=>{ draw(Math.floor(((n-t0)/1000)%(frames/fps+1)*fps)); requestAnimationFrame(loop); }; // 1 s extra hold, then loops
  addEventListener('click',()=>{t0=performance.now()}); requestAnimationFrame(loop);
}
