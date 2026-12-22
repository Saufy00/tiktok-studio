import fs from 'fs';
import {createRequire} from 'module';
const require = createRequire('/home/claude/tiktok-studio/package.json');
const topo = require('topojson-client');
const d3 = require('d3-geo');
const world = JSON.parse(fs.readFileSync('/home/claude/tiktok-studio/node_modules/world-atlas/countries-50m.json'));
const countries = topo.feature(world, world.objects.countries).features;
const byName = n => countries.find(c => c.properties.name === n);
const W = 1080, H = 1080;
const LAND = '#DCD4C4', HI = '#D96B43', BORDER = '#A59C8E';
function render({name, fitTo, rotate, highlight = [], pins = [], route = null, scaleMul = 1, proj = 'mercator'}) {
  const p = proj === 'ortho' ? d3.geoOrthographic().rotate(rotate) : d3.geoMercator();
  p.fitExtent([[90, 90], [W - 90, H - 90]], fitTo);
  if (scaleMul !== 1) { const c = p.invert([W/2, H/2]); p.scale(p.scale()*scaleMul); const c2 = p(c); const t = p.translate(); p.translate([t[0] + W/2 - c2[0], t[1] + H/2 - c2[1]]); }
  const path = d3.geoPath(p);
  let s = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}">`;
  if (proj === 'ortho') s += `<path d="${path({type:'Sphere'})}" fill="#E9E4DA" stroke="${BORDER}" stroke-width="2"/>`;
  for (const c of countries) {
    const d = path(c); if (!d) continue;
    const hi = highlight.includes(c.properties.name);
    s += `<path class="${hi ? 'hi' : 'land'}" d="${d}" fill="${hi ? HI : LAND}" stroke="${BORDER}" stroke-width="${hi ? 2 : 1.2}" stroke-linejoin="round"/>`;
  }
  if (route) {
    const pts = route.map(r => p(r));
    let d = `M${pts[0][0]},${pts[0][1]}`;
    for (let i = 1; i < pts.length; i++) { const a = pts[i-1], b = pts[i]; const mx = (a[0]+b[0])/2, my = Math.min(a[1], b[1]) - Math.abs(b[0]-a[0])*0.25; d += ` Q${mx},${my} ${b[0]},${b[1]}`; }
    s += `<path class="route" d="${d}" fill="none" stroke="#1A1A1A" stroke-width="7" stroke-dasharray="18 14" stroke-linecap="round"/>`;
  }
  for (const [lon, lat, id] of pins) { const [x, y] = p([lon, lat]); s += `<g class="pin" id="${id}" transform="translate(${x.toFixed(1)},${y.toFixed(1)})"><circle r="16" fill="#1A1A1A"/><circle r="7" fill="#F2F0EC"/></g>`; }
  s += '</svg>';
  fs.writeFileSync(`/home/claude/ep001/map-${name}.svg`, s);
}
const usa = byName('United States of America');
const hawaiiBox = {type:'Polygon', coordinates:[[[-160.6,18.8],[-160.6,22.4],[-154.7,22.4],[-154.7,18.8],[-160.6,18.8]]]};
const usaHawaii = {...usa, geometry: {type:'MultiPolygon', coordinates: usa.geometry.coordinates.filter(poly => poly[0].every(([x]) => x < -150 && x > -162))}};
countries.push({...usaHawaii, properties:{name:'Hawaii'}});
render({name:'hawaii', fitTo: hawaiiBox, highlight:['Hawaii']});
render({name:'italy', fitTo: byName('Italy'), highlight:['Italy'], scaleMul: 0.8});
render({name:'canada', fitTo: {type:'Polygon',coordinates:[[[-100,38],[-100,56],[-60,56],[-60,38],[-100,38]]]}, highlight:['Canada'], pins:[[-82.19,42.40,'chatham']]});
render({name:'route', proj:'ortho', rotate:[28,-45], fitTo:{type:'Sphere'}, highlight:['Greece','Italy','Canada'], route:[[23.73,37.98],[14.27,40.85],[-82.19,42.40]], pins:[[23.73,37.98,'greece'],[14.27,40.85,'naples'],[-82.19,42.40,'canada']]});
console.log('ok');
