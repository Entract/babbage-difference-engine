// The sounds of the walk-around page (vr.html).
// When, where and how hard something knocks comes from vr/strikes.bin. That was read from the recorded movement: a part that is struck starts from rest, a part that meets a stop comes to rest.
// What a knock sounds like is made up here: a short burst without a clear note, lower and longer for a large part, higher and shorter for a small one. There is no recording of an engine in it.
const TAU = 2*Math.PI, dice = seed => () => (seed = seed*48271%2147483647)/2147483647;

export async function strikes(url = 'vr/strikes.bin') {
  const r = await fetch(url); if (!r.ok) throw Error('no sounds'); const b = await new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(), n = new DataView(b).getUint32(0,true), head = JSON.parse(new TextDecoder().decode(new Uint8Array(b,4,n))), q = new Uint8Array(b,4+n), N = head.count, kinds = head.sizes.length;
  const deg = new Uint16Array(N), place = new Uint8Array(N), size = new Uint8Array(N), force = new Float32Array(N), many = new Uint8Array(N); let p = 0, d = 0; for (let i = 0; i < N; i++) { let v = 0, m = 1, c; do { c = q[p++]; v += (c&127)*m; m *= 128; } while (c > 127); deg[i] = d += v; const k = q[p++]; place[i] = Math.floor(k/kinds); size[i] = k%kinds; force[i] = 2**(q[p++]/16); many[i] = q[p++]; }
  return { ...head, deg, place, size, force, many };
}

// The last step before the ears, for everything that sounds. Voice, music and engine together can be louder than a headset can play; it would cut the peaks off, and that sounds fuzzy. Here they are held back softly instead
export function ears(ctx) { const all = ctx.createGain(), roof = ctx.createDynamicsCompressor(), out = ctx.createGain(); for (const [k,v] of Object.entries({ threshold: -4, knee: 0, ratio: 20, attack: .002, release: .16 })) roof[k].value = v; out.gain.value = .82; all.connect(roof); roof.connect(out); out.connect(ctx.destination); all.end = out; all.roof = roof; return all; }
// A voice from a place in the room: how far to the left or right (never only in one ear), and how loud from there. Without the browser's model of a head, which colours a voice
export const LOUD = 1.35, toward = (at, eye, fwd) => { const x = at[0]-eye.x, y = at[1]-eye.y, z = at[2]-eye.z, d = Math.hypot(x,y,z), l = Math.hypot(fwd.x,fwd.z)*Math.max(.3,Math.hypot(x,z)) || 1; return [.4*(z*fwd.x-x*fwd.z)/l,1.6/(1.6+.35*Math.max(0,d-1.6))]; };

// one knock, for a part of so many cubic centimetres
function knock(ctx, cm3, rnd) {
  const R = ctx.sampleRate, low = Math.min(3600,2600*(100/cm3)**.2), ring = .011*(cm3/100)**.2, T = Math.min(.5,ring*8+.03), n = Math.ceil(T*R), x = new Float32Array(n);
  for (let k = 0; k < 22; k++) { const f = low*(.62+.33*k*(1+.25*rnd()))*(.96+.08*rnd()); if (f > 11000) break; const a = (.35+rnd())*(low/f)**.95, t = ring*(low/f)**.55*(.7+.6*rnd()), w = TAU*f/R, c = 2*Math.cos(w), fade = Math.exp(-1/(t*R)); const at = rnd()*TAU; let y0 = Math.sin(at), y1 = Math.sin(at-w), e = a; for (let i = 0; i < n; i++) { x[i] += y0*e; const y = c*y0-y1; y1 = y0; y0 = y; e *= fade; } }
  let s1 = 0, s2 = 0; const g = 1-Math.exp(-TAU*Math.min(6500,low*2.6)/R), h = 1-Math.exp(-TAU*low*.5/R), short = Math.exp(-1/(.0045*R)), long = Math.exp(-1/(ring*1.6*R)); let a = 3.2, b = .7; for (let i = 0; i < n; i++) { const w = rnd()*2-1; s1 += (w-s1)*g; s2 += (s1-s2)*h; x[i] += (s1-s2)*(a+b); a *= short; b *= long; }      // the rattle of surfaces that touch
  if (cm3 > 300) { const f = 95+60*rnd(), t = .022+.006*Math.log2(cm3/300); for (let i = 0; i < n; i++) x[i] += .45*Math.sin(TAU*f*i/R)*Math.exp(-i/R/t); }      // frame and floor take up the knock of a heavy part
  const soft = Math.round(.0011*R), end = Math.round(.012*R); let top = 0; for (let i = 0; i < n; i++) { if (i < soft) x[i] *= .5-.5*Math.cos(Math.PI*i/soft); if (n-i < end) x[i] *= (n-i)/end; top = Math.max(top,Math.abs(x[i])); } const out = ctx.createBuffer(1,n,R), d = out.getChannelData(0); for (let i = 0; i < n; i++) d[i] = x[i]/top; return out;
}

// everything that sounds, except the music. ctx may also be an offline one, to write a piece down
export function clatter(ctx, S, out, { spatial = true, film = false, rate = 33 } = {}) {      // rate: how much of it goes by in a second at the usual speed
  const rnd = dice(1846), bank = S.sizes.map(v => [0,1,2,3,4].map(() => knock(ctx,v,rnd))), R = ctx.sampleRate, node = (k, set = {}) => { const g = ctx['create'+k](); for (const [a,v] of Object.entries(set)) if (g[a] instanceof AudioParam) g[a].value = v; else g[a] = v; return g; };
  const all = node('Gain',{ gain: 1 }), dry = node('Gain',{ gain: 1 }), wet = node('Gain',{ gain: .5 }), dull = node('BiquadFilter',{ type: 'highshelf', frequency: 3200, gain: -7 }), hold = node('DynamicsCompressor',{ threshold: -20, knee: 12, ratio: 5, attack: .002, release: .12 }), roof = node('DynamicsCompressor',{ threshold: -9, knee: 3, ratio: 20, attack: .001, release: .08 }); dry.connect(dull); wet.connect(dull); dull.connect(hold); hold.connect(roof); roof.connect(all); all.connect(out);
  // the workshop answers: half a second, duller and duller
  const hall = node('Convolver'), len = Math.round(.55*R), h = ctx.createBuffer(2,len,R); for (let c = 0; c < 2; c++) { const d = h.getChannelData(c); let y = 0; for (let i = 0; i < len; i++) { const t = i/R; y += ((rnd()*2-1)-y)*Math.min(1,.55*Math.exp(-t*5)+.05); d[i] = y*Math.exp(-t*11)*Math.min(1,t/.004); } } hall.buffer = h; hall.connect(wet);
  const spots = S.places.map(([x,y,z]) => { const g = node('Gain'), p = node('Panner',{ panningModel: spatial ? 'HRTF' : 'equalpower', distanceModel: 'inverse', refDistance: 1.1, rolloffFactor: .85, positionX: x, positionY: y, positionZ: z }); g.connect(p); p.connect(dry); const send = node('Gain',{ gain: .32 }); g.connect(send); send.connect(hall); return g; });
  // the turning itself: rollers on cams and shafts in their bearings, a low rustle that rises with the speed
  const noise = ctx.createBuffer(1,4*R,R), nd = noise.getChannelData(0); { let y = 0; const m = R>>2, raw = new Float32Array(nd.length+m); for (let i = 0; i < raw.length; i++) raw[i] = y = .985*y+.06*(rnd()*2-1); for (let i = 0; i < nd.length; i++) { const u = Math.min(1,i/m); nd[i] = raw[i]*Math.sqrt(u)+(i < m ? raw[nd.length+i]*Math.sqrt(1-u) : 0); } } const bed = node('BufferSource',{ buffer: noise, loop: true }), band = node('BiquadFilter',{ type: 'bandpass', frequency: 260, Q: .6 }), rub = node('Gain',{ gain: 0 }); bed.connect(band); band.connect(rub); rub.connect(dry); bed.start();
  let next = 0, live = [];      // live: when each sound that is under way ends
  return { all,
    // the crank has gone from degree a to degree b in dt seconds, beginning at the time t
    turn(a, b, dt, t = ctx.currentTime+.015) {
      const v = (b-a)/Math.max(dt,1e-3); rub.gain.setTargetAtTime(b > a ? .09*Math.min(2,v/rate)**.8*(.75+.25*Math.cos(b*TAU/180)) : 0,t,.09); if (b <= a) return;
      if (next && S.deg[next-1] > a || next < S.count && S.deg[next] < a-400) { let lo = 0, hi = S.count; while (lo < hi) { const m = (lo+hi)>>1; if (S.deg[m] <= a) lo = m+1; else hi = m; } next = lo; } while (next < S.count && S.deg[next] <= a) next++;
      live = live.filter(e => e > t); const one = Math.min(.05,1/v), quick = Math.min(1.7,Math.max(.4,(v/rate)**.4)); for (; next < S.count && S.deg[next] <= b; next++) { const E = S.force[next], n = Math.min(3,S.many[next]), loud = .95*(E/1500)**.68*quick/Math.sqrt(n); const t0 = t+(S.deg[next]-a)/(b-a)*dt; if (film ? live.length > 70 && E < 60 : live.length > 28 && E < 60 || live.length > 56 && E < 600) continue;      // more than that nobody can tell apart, and a headset has little time. The film is not made on a headset and gets more of them
       
        for (let k = 0; k < n; k++) { const src = ctx.createBufferSource(), g = ctx.createGain(), set = bank[S.size[next]]; src.buffer = set[Math.floor(rnd()*set.length)]; src.playbackRate.value = .9+.2*rnd(); g.gain.value = loud*(.75+.5*rnd()); src.connect(g); g.connect(spots[S.place[next]]); src.onended = () => g.disconnect(); const s = t0+(k ? rnd() : rnd()*.3)*one; src.start(s); live.push(s+src.buffer.duration); } }
    } };
}
