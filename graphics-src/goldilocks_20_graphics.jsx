import { useState, useEffect } from "react";

// ─── DESIGN TOKENS ────────────────────────────────────────────
const C = {
  bg: "#FAFAF8", card: "#FFFFFF", dark: "#141414", mid: "#5C5C5C", light: "#E4E4E0",
  accent: "#2B5A82", green: "#2D6A4F", red: "#B83A2A", amber: "#A37B00",
  blue2: "#4388B5", pale: "#F2F2EE", muted: "#8E8E88", vlight: "#F7F7F5",
};
const F = { serif: "Georgia, 'Times New Roman', serif", sans: "'Helvetica Neue', Helvetica, Arial, sans-serif" };

// ─── MICRO COMPONENTS ─────────────────────────────────────────
const Tag = ({ children, color = C.accent }) => (
  <span style={{ fontSize: 9, fontFamily: F.sans, fontWeight: 600, color, background: `${color}11`, padding: "2px 6px", borderRadius: 3, letterSpacing: 0.5 }}>{children}</span>
);

// ─── SVG GRAPHICS (20 total) ──────────────────────────────────

// G1: Triple Coincidence
const G1 = () => (
  <svg viewBox="0 0 600 320" style={{ width: "100%", display: "block" }}>
    <circle cx="210" cy="170" r="95" fill="none" stroke={C.accent} strokeWidth="1.5" opacity="0.25" />
    <circle cx="300" cy="320" r="95" fill="none" stroke={C.green} strokeWidth="1.5" opacity="0.25" />
    <circle cx="390" cy="170" r="95" fill="none" stroke={C.red} strokeWidth="1.5" opacity="0.25" />
    <text x="160" y="105" textAnchor="middle" fontSize="13" fill={C.accent} fontFamily={F.serif} fontWeight="700">Counterparty</text>
    <text x="160" y="121" textAnchor="middle" fontSize="10" fill={C.mid} fontFamily={F.sans}>Must want what you have</text>
    <text x="440" y="105" textAnchor="middle" fontSize="13" fill={C.red} fontFamily={F.serif} fontWeight="700">Value Match</text>
    <text x="440" y="121" textAnchor="middle" fontSize="10" fill={C.mid} fontFamily={F.sans}>Must agree on ratio</text>
    <text x="300" y="298" textAnchor="middle" fontSize="13" fill={C.green} fontFamily={F.serif} fontWeight="700">Time</text>
    <text x="300" y="314" textAnchor="middle" fontSize="10" fill={C.mid} fontFamily={F.sans}>Must coincide in moment</text>
    <circle cx="300" cy="195" r="22" fill={C.dark} opacity="0.06" />
    <text x="300" y="192" textAnchor="middle" fontSize="11" fill={C.dark} fontFamily={F.serif} fontWeight="700">Trade</text>
    <text x="300" y="205" textAnchor="middle" fontSize="9" fill={C.red} fontFamily={F.sans} fontStyle="italic">Vanishingly rare</text>
  </svg>
);

// G2: Search Cost
const G2 = () => (
  <svg viewBox="0 0 600 260" style={{ width: "100%", display: "block" }}>
    <line x1="70" y1="210" x2="550" y2="210" stroke={C.light} strokeWidth="1" />
    <line x1="70" y1="40" x2="70" y2="210" stroke={C.light} strokeWidth="1" />
    <text x="310" y="245" textAnchor="middle" fontSize="10" fill={C.muted} fontFamily={F.sans}>Number of actors (N)</text>
    <text x="25" y="125" textAnchor="middle" fontSize="10" fill={C.muted} fontFamily={F.sans} transform="rotate(-90,25,125)">Search interfaces</text>
    {/* N^2 curve */}
    <path d={`M70,210 ${Array.from({length:50},(_,i)=>{const n=i/49;return`L${70+n*480},${210-n*n*165}`;}).join(' ')}`} fill="none" stroke={C.red} strokeWidth="2.5" />
    {/* N curve */}
    <path d={`M70,210 ${Array.from({length:50},(_,i)=>{const n=i/49;return`L${70+n*480},${210-n*165}`;}).join(' ')}`} fill="none" stroke={C.green} strokeWidth="2.5" />
    <text x="530" y="52" fontSize="12" fill={C.red} fontFamily={F.serif} fontWeight="700">N(N-1)/2</text>
    <text x="530" y="66" fontSize="9" fill={C.mid} fontFamily={F.sans}>Barter pairs</text>
    <text x="530" y="120" fontSize="12" fill={C.green} fontFamily={F.serif} fontWeight="700">N</text>
    <text x="530" y="134" fontSize="9" fill={C.mid} fontFamily={F.sans}>Currency links</text>
    <line x1="310" y1="210" x2="310" y2="50" stroke={C.muted} strokeWidth="0.5" strokeDasharray="4,4" />
    <text x="310" y="225" textAnchor="middle" fontSize="9" fill={C.dark} fontFamily={F.sans} fontWeight="600">100 actors</text>
    <text x="310" y="44" textAnchor="middle" fontSize="9" fill={C.dark} fontFamily={F.sans} fontStyle="italic">4,950 pairs vs 100 links</text>
  </svg>
);

// G3: Constraint Relaxation
const G3 = () => (
  <svg viewBox="0 0 600 200" style={{ width: "100%", display: "block" }}>
    {[
      { label: "Counterparty", from: "Must find exact match", to: "Anyone who accepts protocol", y: 20, c: C.accent },
      { label: "Time", from: "Must trade simultaneously", to: "Hold value across time", y: 75, c: C.green },
      { label: "Value", from: "Must match exactly", to: "Divisible, fungible units", y: 130, c: C.red },
    ].map((r,i) => (
      <g key={i}>
        <rect x="30" y={r.y} width="170" height="42" rx="4" fill={C.pale} stroke={C.light} />
        <text x="115" y={r.y+18} textAnchor="middle" fontSize="12" fill={r.c} fontFamily={F.serif} fontWeight="700">{r.label}</text>
        <text x="115" y={r.y+33} textAnchor="middle" fontSize="9" fill={C.mid} fontFamily={F.sans}>{r.from}</text>
        <line x1="210" y1={r.y+21} x2="280" y2={r.y+21} stroke={C.muted} strokeWidth="1" markerEnd="url(#arr)" />
        <rect x="290" y={r.y} width="280" height="42" rx="4" fill="none" stroke={r.c} strokeWidth="1.5" />
        <text x="430" y={r.y+26} textAnchor="middle" fontSize="11" fill={C.dark} fontFamily={F.sans}>{r.to}</text>
      </g>
    ))}
    <defs><marker id="arr" markerWidth="7" markerHeight="5" refX="7" refY="2.5" orient="auto"><path d="M0,0 L7,2.5 L0,5" fill={C.muted}/></marker></defs>
    <text x="115" y="192" textAnchor="middle" fontSize="10" fill={C.red} fontFamily={F.sans} fontWeight="600">Barter: rigid</text>
    <text x="430" y="192" textAnchor="middle" fontSize="10" fill={C.green} fontFamily={F.sans} fontWeight="600">Currency: flexible</text>
  </svg>
);

// G4: Emergence Ladder
const G4 = () => (
  <svg viewBox="0 0 600 260" style={{ width: "100%", display: "block" }}>
    {[
      { label: "Individual belief", q: '"I think this honey is worth trading for"', y: 210, w: 140 },
      { label: "Bilateral acceptance", q: '"We both agree honey has trade value"', y: 165, w: 220 },
      { label: "Intersubjective norm", q: '"Everyone around here uses honey"', y: 120, w: 320 },
      { label: "Protocol emergence", q: '"Honey is money in this transactome"', y: 75, w: 420 },
      { label: "Network Capital", q: '"Value = f(nodes, flow, expectations)"', y: 30, w: 520 },
    ].map((s,i) => (
      <g key={i}>
        <rect x={300-s.w/2} y={s.y} width={s.w} height="32" rx="3" fill={i===4?C.dark:C.pale} stroke={i===4?"none":C.light} />
        <text x="300" y={s.y+14} textAnchor="middle" fontSize="11" fill={i===4?"#fff":C.accent} fontFamily={F.serif} fontWeight="700">{s.label}</text>
        <text x="300" y={s.y+26} textAnchor="middle" fontSize="8" fill={i===4?"rgba(255,255,255,0.6)":C.muted} fontFamily={F.sans}>{s.q}</text>
      </g>
    ))}
  </svg>
);

// G5: Network State Resolution
const G5 = () => {
  const nodes = [[80,105],[130,75],[110,145],[170,120],[210,95],[150,170]];
  const emojis = ["A","F","H","C","T","G"];
  const after = [[375,88],[400,165],[465,78],[480,155],[430,195],[360,138]];
  return (
    <svg viewBox="0 0 600 240" style={{ width: "100%", display: "block" }}>
      <text x="140" y="40" textAnchor="middle" fontSize="11" fill={C.red} fontFamily={F.serif} fontWeight="700">Before: unresolved gradients</text>
      {nodes.map(([x,y],i) => (
        <g key={`b${i}`}>
          <circle cx={x} cy={y} r="14" fill={C.pale} stroke={C.light} strokeWidth="1.5" />
          <text x={x} y={y+4} textAnchor="middle" fontSize="9" fill={C.mid} fontFamily={F.sans} fontWeight="600">{emojis[i]}</text>
        </g>
      ))}
      {[[0,1],[1,3],[2,4]].map(([a,b],i) => <line key={`bl${i}`} x1={nodes[a][0]} y1={nodes[a][1]} x2={nodes[b][0]} y2={nodes[b][1]} stroke={C.red} strokeWidth="0.8" strokeDasharray="3,3" opacity="0.5" />)}
      <text x="140" y="205" textAnchor="middle" fontSize="9" fill={C.mid} fontFamily={F.sans} fontStyle="italic">High search cost. Low flow.</text>
      <line x1="260" y1="125" x2="325" y2="125" stroke={C.dark} strokeWidth="2" />
      <polygon points="322,121 330,125 322,129" fill={C.dark} />
      <text x="292" y="118" textAnchor="middle" fontSize="10" fill={C.accent} fontFamily={F.sans} fontWeight="700">+ $</text>
      <text x="440" y="40" textAnchor="middle" fontSize="11" fill={C.green} fontFamily={F.serif} fontWeight="700">After: state resolved</text>
      <circle cx="430" cy="130" r="20" fill={C.accent} />
      <text x="430" y="135" textAnchor="middle" fontSize="14" fill="#fff" fontFamily={F.serif} fontWeight="700">$</text>
      {after.map(([x,y],i) => (
        <g key={`a${i}`}>
          <line x1="430" y1="130" x2={x} y2={y} stroke={C.green} strokeWidth="1.2" opacity="0.35" />
          <circle cx={x} cy={y} r="12" fill={C.pale} stroke={C.green} strokeWidth="1.5" />
          <text x={x} y={y+4} textAnchor="middle" fontSize="8" fill={C.mid} fontFamily={F.sans} fontWeight="600">{emojis[i]}</text>
        </g>
      ))}
      <text x="440" y="230" textAnchor="middle" fontSize="9" fill={C.mid} fontFamily={F.sans} fontStyle="italic">Low search cost. Maximum flow.</text>
    </svg>
  );
};

// G6: Currency as Information
const G6 = () => (
  <svg viewBox="0 0 600 180" style={{ width: "100%", display: "block" }}>
    {[
      { label: "Physical substrate", sub: "Paper, metal, electrons", val: "$0.12", note: "Cost of a $100 bill", x: 100, dark: false },
      { label: "Legal claim", sub: "Redeemable for... taxes", val: "≈ 0", note: "No gold backing since 1971", x: 300, dark: false },
      { label: "Network information", sub: "330M nodes × expectations", val: "$100", note: "Acceptance × flow × stability", x: 500, dark: true },
    ].map((s,i) => (
      <g key={i}>
        <rect x={s.x-85} y="15" width="170" height="120" rx="5" fill={s.dark?C.dark:C.pale} stroke={s.dark?"none":C.light} />
        <text x={s.x} y="38" textAnchor="middle" fontSize="10" fill={s.dark?C.blue2:C.muted} fontFamily={F.sans} fontWeight="600">{s.label}</text>
        <text x={s.x} y="54" textAnchor="middle" fontSize="9" fill={s.dark?"rgba(255,255,255,0.5)":C.mid} fontFamily={F.sans}>{s.sub}</text>
        <text x={s.x} y="88" textAnchor="middle" fontSize="22" fill={s.dark?"#fff":C.dark} fontFamily={F.serif} fontWeight="700">{s.val}</text>
        <text x={s.x} y="118" textAnchor="middle" fontSize="8" fill={s.dark?"rgba(255,255,255,0.4)":C.muted} fontFamily={F.sans} fontStyle="italic">{s.note}</text>
      </g>
    ))}
    <text x="300" y="160" textAnchor="middle" fontSize="10" fill={C.accent} fontFamily={F.sans} fontWeight="600">100% of value comes from network belief, not the paper</text>
  </svg>
);

// G7: Search Space Topology
const G7 = () => {
  const n=8, r=55;
  const pts = (cx,cy) => Array.from({length:n},(_,i)=>{ const a=(i/n)*Math.PI*2; return [cx+Math.cos(a)*r,cy+Math.sin(a)*r]; });
  const left=pts(150,120), right=pts(450,120);
  return (
    <svg viewBox="0 0 600 210" style={{ width: "100%", display: "block" }}>
      <text x="150" y="32" textAnchor="middle" fontSize="11" fill={C.red} fontFamily={F.serif} fontWeight="700">Barter: N(N−1)/2 pairs</text>
      {left.map(([x,y],i)=>left.map(([x2,y2],j)=>j>i?<line key={`l${i}${j}`} x1={x} y1={y} x2={x2} y2={y2} stroke={C.red} strokeWidth="0.6" opacity="0.2"/>:null))}
      {left.map(([x,y],i)=><circle key={`ln${i}`} cx={x} cy={y} r="7" fill={C.pale} stroke={C.red} strokeWidth="1.2"/>)}
      <text x="150" y="198" textAnchor="middle" fontSize="9" fill={C.mid} fontFamily={F.sans}>8 actors = 28 search pairs</text>
      <text x="450" y="32" textAnchor="middle" fontSize="11" fill={C.green} fontFamily={F.serif} fontWeight="700">Currency: N links via $</text>
      <circle cx="450" cy="120" r="16" fill={C.accent}/>
      <text x="450" y="125" textAnchor="middle" fontSize="11" fill="#fff" fontFamily={F.serif} fontWeight="700">$</text>
      {right.map(([x,y],i)=>(
        <g key={`rn${i}`}>
          <line x1="450" y1="120" x2={x} y2={y} stroke={C.green} strokeWidth="1" opacity="0.4"/>
          <circle cx={x} cy={y} r="7" fill={C.pale} stroke={C.green} strokeWidth="1.2"/>
        </g>
      ))}
      <text x="450" y="198" textAnchor="middle" fontSize="9" fill={C.mid} fontFamily={F.sans}>8 actors = 8 protocol links</text>
    </svg>
  );
};

// G8: Transaction Probability
const G8 = () => (
  <svg viewBox="0 0 600 230" style={{ width: "100%", display: "block" }}>
    <line x1="70" y1="185" x2="540" y2="185" stroke={C.light} strokeWidth="1"/>
    <line x1="70" y1="35" x2="70" y2="185" stroke={C.light} strokeWidth="1"/>
    <text x="305" y="215" textAnchor="middle" fontSize="10" fill={C.muted} fontFamily={F.sans}>Network distance (hops / time / geography)</text>
    <text x="30" y="110" textAnchor="middle" fontSize="10" fill={C.muted} fontFamily={F.sans} transform="rotate(-90,30,110)">P(transaction)</text>
    <path d={`M70,185 ${Array.from({length:60},(_,i)=>{const t=i/59;const x=70+t*470;const y=185-Math.exp(-((t-0.08)**2)/0.002)*140;return`L${x},${y}`;}).join(' ')}`} fill="none" stroke={C.red} strokeWidth="2.5"/>
    <path d={`M70,185 ${Array.from({length:60},(_,i)=>{const t=i/59;const x=70+t*470;const y=185-Math.exp(-((t-0.38)**2)/0.05)*110;return`L${x},${y}`;}).join(' ')}`} fill="none" stroke={C.green} strokeWidth="2.5"/>
    <text x="140" y="50" fontSize="11" fill={C.red} fontFamily={F.sans} fontWeight="600">Barter</text>
    <text x="140" y="64" fontSize="8" fill={C.mid} fontFamily={F.sans}>Nearby, now, exact match only</text>
    <text x="360" y="82" fontSize="11" fill={C.green} fontFamily={F.sans} fontWeight="600">Currency</text>
    <text x="360" y="96" fontSize="8" fill={C.mid} fontFamily={F.sans}>Distant, deferred, any ratio</text>
  </svg>
);

// G9: Inflation Bargain
const G9 = () => (
  <svg viewBox="0 0 600 210" style={{ width: "100%", display: "block" }}>
    <line x1="300" y1="40" x2="300" y2="58" stroke={C.dark} strokeWidth="2.5"/>
    <polygon points="293,40 307,40 300,32" fill={C.dark}/>
    <line x1="135" y1="65" x2="465" y2="65" stroke={C.dark} strokeWidth="2.5"/>
    <line x1="135" y1="65" x2="135" y2="88" stroke={C.dark} strokeWidth="1.5"/>
    <rect x="50" y="88" width="170" height="90" rx="5" fill="#FEF5E7" stroke={C.amber} strokeWidth="1"/>
    <text x="135" y="112" textAnchor="middle" fontSize="13" fill={C.amber} fontFamily={F.serif} fontWeight="700">COST</text>
    <text x="135" y="132" textAnchor="middle" fontSize="10" fill={C.mid} fontFamily={F.sans}>~2% annual depreciation</text>
    <text x="135" y="148" textAnchor="middle" fontSize="10" fill={C.mid} fontFamily={F.sans}>$0.17/month on $100</text>
    <text x="135" y="168" textAnchor="middle" fontSize="9" fill={C.amber} fontFamily={F.sans} fontStyle="italic">Trivial</text>
    <line x1="465" y1="65" x2="465" y2="78" stroke={C.dark} strokeWidth="1.5"/>
    <rect x="365" y="78" width="200" height="110" rx="5" fill="#E8F5E9" stroke={C.green} strokeWidth="1"/>
    <text x="465" y="102" textAnchor="middle" fontSize="13" fill={C.green} fontFamily={F.serif} fontWeight="700">BENEFIT</text>
    <text x="465" y="122" textAnchor="middle" fontSize="10" fill={C.mid} fontFamily={F.sans}>Search function resolved</text>
    <text x="465" y="138" textAnchor="middle" fontSize="10" fill={C.mid} fontFamily={F.sans}>330M counterparties</text>
    <text x="465" y="154" textAnchor="middle" fontSize="10" fill={C.mid} fontFamily={F.sans}>Any trade, any time, any value</text>
    <text x="465" y="178" textAnchor="middle" fontSize="9" fill={C.green} fontFamily={F.sans} fontStyle="italic">$28T annual GDP network access</text>
  </svg>
);

// G10: Net Utility vs Inflation
const G10 = () => (
  <svg viewBox="0 0 600 250" style={{ width: "100%", display: "block" }}>
    <line x1="80" y1="200" x2="540" y2="200" stroke={C.light} strokeWidth="1"/>
    <line x1="80" y1="35" x2="80" y2="200" stroke={C.light} strokeWidth="1"/>
    <text x="310" y="235" textAnchor="middle" fontSize="10" fill={C.muted} fontFamily={F.sans}>Inflation rate (π)</text>
    <text x="40" y="118" textAnchor="middle" fontSize="10" fill={C.muted} fontFamily={F.sans} transform="rotate(-90,40,118)">Net holder utility</text>
    {/* Goldilocks zone */}
    <rect x={80+(3.5/22)*460} y="38" width={(3.5/22)*460} height="162" fill={C.green} opacity="0.06" rx="3"/>
    {/* Curve */}
    <path d={`M80,200 ${Array.from({length:60},(_,i)=>{const t=-2+(i/59)*22;const x=80+(i/59)*460;const u=-((t-2)**2)/22+5.5;const y=200-Math.max(u,-2.5)*26;return`L${x},${y}`;}).join(' ')}`} fill="none" stroke={C.accent} strokeWidth="2.5"/>
    <circle cx={80+(4/22)*460} cy={200-5.5*26} r="5" fill={C.green}/>
    <text x={80+(4/22)*460} y={200-5.5*26-14} textAnchor="middle" fontSize="12" fill={C.green} fontFamily={F.serif} fontWeight="700">~2%</text>
    <text x={80+(4.5/22)*460} y="52" textAnchor="middle" fontSize="10" fill={C.green} fontFamily={F.sans} fontWeight="600">Goldilocks zone</text>
    <text x="108" y="52" fontSize="10" fill={C.red} fontFamily={F.sans}>Deflation</text>
    <text x="108" y="66" fontSize="8" fill={C.mid} fontFamily={F.sans}>Hoarding kills flow</text>
    <text x="480" y="52" fontSize="10" fill={C.red} fontFamily={F.sans}>High inflation</text>
    <text x="480" y="66" fontSize="8" fill={C.mid} fontFamily={F.sans}>Rejection kills trust</text>
    {[-2,0,2,5,10,15,20].map((v,i)=>{const x=80+((v+2)/22)*460;return <text key={i} x={x} y="215" textAnchor="middle" fontSize="8" fill={C.muted} fontFamily={F.sans}>{v}%</text>;})}
  </svg>
);

// G11: Three States
const G11 = () => (
  <svg viewBox="0 0 600 200" style={{ width: "100%", display: "block" }}>
    {[
      { label: "Asset", desc: "HOLD — expected gain", flow: "Zero flow", c: C.accent, x: 100 },
      { label: "Currency", desc: "HOLD briefly → SPEND", flow: "Maximum flow", c: C.green, x: 300 },
      { label: "Wasting", desc: "DUMP — value declining", flow: "Chaotic flow", c: C.red, x: 500 },
    ].map((s,i) => (
      <g key={i}>
        <rect x={s.x-80} y="30" width="160" height="100" rx="5" fill={C.card} stroke={s.c} strokeWidth="2"/>
        <text x={s.x} y="58" textAnchor="middle" fontSize="14" fill={s.c} fontFamily={F.serif} fontWeight="700">{s.label}</text>
        <text x={s.x} y="80" textAnchor="middle" fontSize="10" fill={C.mid} fontFamily={F.sans}>{s.desc}</text>
        <text x={s.x} y="115" textAnchor="middle" fontSize="10" fill={s.c} fontFamily={F.sans} fontWeight="600">{s.flow}</text>
      </g>
    ))}
    <line x1="185" y1="80" x2="212" y2="80" stroke={C.dark} strokeWidth="1" markerEnd="url(#arr2)"/>
    <text x="198" y="72" textAnchor="middle" fontSize="8" fill={C.mid} fontFamily={F.sans}>π ↑</text>
    <line x1="385" y1="80" x2="412" y2="80" stroke={C.dark} strokeWidth="1" markerEnd="url(#arr2)"/>
    <text x="398" y="72" textAnchor="middle" fontSize="8" fill={C.mid} fontFamily={F.sans}>π ↑↑</text>
    <defs><marker id="arr2" markerWidth="7" markerHeight="5" refX="7" refY="2.5" orient="auto"><path d="M0,0 L7,2.5 L0,5" fill={C.dark}/></marker></defs>
    <rect x="200" y="150" width="200" height="32" rx="4" fill={C.green} fillOpacity="0.08" stroke={C.green}/>
    <text x="300" y="170" textAnchor="middle" fontSize="10" fill={C.green} fontFamily={F.serif} fontWeight="700">Goldilocks Rate keeps goods here</text>
  </svg>
);

// G12: Positive Externalities
const G12 = () => (
  <svg viewBox="0 0 600 190" style={{ width: "100%", display: "block" }}>
    {[
      { name: "Language", users: "~1.5B", ext: "Each speaker makes protocol more useful", age: "~100,000y", x: 100 },
      { name: "Currency", users: "~330M ($)", ext: "Each acceptor increases trade optionality", age: "~5,000y", x: 300 },
      { name: "TCP/IP", users: "~5.4B", ext: "Each node grows the information network", age: "~50y", x: 500 },
    ].map((p,i) => (
      <g key={i}>
        <rect x={p.x-80} y="10" width="160" height="145" rx="5" fill={C.card} stroke={C.light}/>
        <text x={p.x} y="38" textAnchor="middle" fontSize="14" fill={C.dark} fontFamily={F.serif} fontWeight="700">{p.name}</text>
        <text x={p.x} y="62" textAnchor="middle" fontSize="18" fill={C.accent} fontFamily={F.serif} fontWeight="700">{p.users}</text>
        <text x={p.x} y="78" textAnchor="middle" fontSize="8" fill={C.muted} fontFamily={F.sans}>nodes</text>
        <text x={p.x} y="102" textAnchor="middle" fontSize="8" fill={C.mid} fontFamily={F.sans}>{p.ext}</text>
        <text x={p.x} y="140" textAnchor="middle" fontSize="9" fill={C.muted} fontFamily={F.sans}>{p.age}</text>
      </g>
    ))}
    <text x="300" y="178" textAnchor="middle" fontSize="10" fill={C.accent} fontFamily={F.sans} fontWeight="600">All three: information protocols with positive network externalities</text>
  </svg>
);

// G13: Metcalfe
const G13 = () => (
  <svg viewBox="0 0 600 230" style={{ width: "100%", display: "block" }}>
    <line x1="80" y1="195" x2="540" y2="195" stroke={C.light} strokeWidth="1"/>
    <line x1="80" y1="35" x2="80" y2="195" stroke={C.light} strokeWidth="1"/>
    <text x="310" y="225" textAnchor="middle" fontSize="10" fill={C.muted} fontFamily={F.sans}>Acceptor nodes (N)</text>
    <path d={`M80,195 ${Array.from({length:40},(_,i)=>{const n=i/39;return`L${80+n*460},${195-n*n*155}`;}).join(' ')}`} fill="none" stroke={C.accent} strokeWidth="2.5"/>
    <text x="510" y="52" fontSize="12" fill={C.accent} fontFamily={F.serif} fontWeight="700">V ∝ N²</text>
    {[{n:0.2,l:"Village",s:"50 nodes"},{n:0.5,l:"City",s:"10K"},{n:0.88,l:"Nation",s:"330M"}].map((m,i) => (
      <g key={i}>
        <circle cx={80+m.n*460} cy={195-m.n*m.n*155} r="4" fill={C.accent}/>
        <line x1={80+m.n*460} y1={195-m.n*m.n*155+6} x2={80+m.n*460} y2="195" stroke={C.accent} strokeWidth="0.5" strokeDasharray="3,3"/>
        <text x={80+m.n*460} y={195-m.n*m.n*155-10} textAnchor="middle" fontSize="10" fill={C.dark} fontFamily={F.sans} fontWeight="600">{m.l}</text>
      </g>
    ))}
  </svg>
);

// G14: Flywheel
const G14 = () => {
  const steps = ["More acceptors","More utility","More holders","More stability","More trust"];
  const r2 = 80;
  return (
    <svg viewBox="0 0 600 260" style={{ width: "100%", display: "block" }}>
      {steps.map((s,i) => {
        const a = (i/5)*Math.PI*2 - Math.PI/2;
        const x = 300+Math.cos(a)*r2, y = 140+Math.sin(a)*r2;
        return (
          <g key={i}>
            <rect x={x-52} y={y-16} width="104" height="32" rx="4" fill={C.card} stroke={C.accent} strokeWidth="1.2"/>
            <text x={x} y={y+4} textAnchor="middle" fontSize="10" fill={C.dark} fontFamily={F.sans} fontWeight="600">{s}</text>
          </g>
        );
      })}
      <text x="300" y="145" textAnchor="middle" fontSize="26" fill={C.green}>↻</text>
      <text x="300" y="250" textAnchor="middle" fontSize="10" fill={C.green} fontFamily={F.sans} fontWeight="600">Positive feedback loop — the rarest of economic properties</text>
    </svg>
  );
};

// G15: Ten Dimensions Radar
const G15 = () => {
  const dims=["Divisibility","Portability","Durability","Fungibility","Verifiability","Scarcity","Stability","Acceptability","Fidelity","Zero intrinsic"];
  const gold=[.7,.3,.95,.8,.6,.9,.7,.5,.8,.2];
  const usd=[.95,.9,.4,.95,.7,.6,.8,.95,.7,.95];
  const btc=[.99,.99,.99,.99,.99,.99,.3,.15,.3,.99];
  const cx=300,cy=130,rd=80;
  const poly=(vals,col)=><polygon points={vals.map((v,i)=>{const a=(i/10)*Math.PI*2-Math.PI/2;return`${cx+Math.cos(a)*rd*v},${cy+Math.sin(a)*rd*v}`;}).join(' ')} fill={col} fillOpacity="0.1" stroke={col} strokeWidth="1.5"/>;
  return (
    <svg viewBox="0 0 600 260" style={{ width: "100%", display: "block" }}>
      {[.25,.5,.75,1].map(s=><polygon key={s} points={dims.map((_,i)=>{const a=(i/10)*Math.PI*2-Math.PI/2;return`${cx+Math.cos(a)*rd*s},${cy+Math.sin(a)*rd*s}`;}).join(' ')} fill="none" stroke={C.light} strokeWidth="0.5"/>)}
      {dims.map((d,i)=>{const a=(i/10)*Math.PI*2-Math.PI/2;const lx=cx+Math.cos(a)*(rd+25);const ly=cy+Math.sin(a)*(rd+25);return <text key={i} x={lx} y={ly+3} textAnchor="middle" fontSize="8" fill={C.mid} fontFamily={F.sans}>{d}</text>;})}
      {poly(gold,C.amber)}{poly(usd,C.green)}{poly(btc,C.accent)}
      <rect x="170" y="232" width="10" height="10" rx="1" fill={C.amber}/><text x="186" y="241" fontSize="10" fill={C.mid} fontFamily={F.sans}>Gold</text>
      <rect x="260" y="232" width="10" height="10" rx="1" fill={C.green}/><text x="276" y="241" fontSize="10" fill={C.mid} fontFamily={F.sans}>USD</text>
      <rect x="340" y="232" width="10" height="10" rx="1" fill={C.accent}/><text x="356" y="241" fontSize="10" fill={C.mid} fontFamily={F.sans}>Bitcoin</text>
    </svg>
  );
};

// G16: Winner Take Most
const G16 = () => {
  const d=[{n:"USD",s:88},{n:"EUR",s:31},{n:"JPY",s:17},{n:"GBP",s:13},{n:"CNY",s:7},{n:"Other 170+",s:44}];
  return (
    <svg viewBox="0 0 600 210" style={{ width: "100%", display: "block" }}>
      <text x="300" y="22" textAnchor="middle" fontSize="9" fill={C.muted} fontFamily={F.sans}>BIS 2022 — of 200% total (both sides of each trade)</text>
      {d.map((c,i)=>{const y=38+i*28;const w=(c.s/100)*400;return(
        <g key={i}>
          <text x="90" y={y+16} textAnchor="end" fontSize="11" fill={C.dark} fontFamily={F.sans} fontWeight={i===0?"700":"400"}>{c.n}</text>
          <rect x="100" y={y} width={w} height="22" rx="2" fill={i===0?C.accent:C.pale} stroke={i===0?"none":C.light}/>
          <text x={106+w} y={y+15} fontSize="10" fill={C.mid} fontFamily={F.sans}>{c.s}%</text>
        </g>
      );})}
      <text x="300" y="210" textAnchor="middle" fontSize="10" fill={C.accent} fontFamily={F.sans} fontWeight="600">Network effects produce power-law concentration</text>
    </svg>
  );
};

// G17: M0/Node Convergence
const G17 = () => {
  const d=[{n:"US",a:0.0},{n:"Japan",a:-0.5},{n:"India",a:3.2},{n:"UK",a:1.3},{n:"Brazil",a:2.8},{n:"Switzerland",a:-1.8}];
  return (
    <svg viewBox="0 0 600 180" style={{ width: "100%", display: "block" }}>
      {d.map((c,i)=>{const x=55+i*92;const h=Math.abs(c.a)/4*55;const y=c.a>=0?115-h:115;return(
        <g key={i}>
          <rect x={x} y={y} width="70" height={h} rx="2" fill={c.a>=0?C.red:C.accent} opacity="0.55"/>
          <line x1={x} y1="115" x2={x+70} y2="115" stroke={C.dark} strokeWidth="0.5"/>
          <text x={x+35} y="140" textAnchor="middle" fontSize="9" fill={C.dark} fontFamily={F.sans}>{c.n}</text>
          <text x={x+35} y="155" textAnchor="middle" fontSize="8" fill={C.muted} fontFamily={F.sans}>{c.a>0?"+":""}{c.a.toFixed(1)}σ</text>
        </g>
      );})}
      <text x="300" y="175" textAnchor="middle" fontSize="9" fill={C.green} fontFamily={F.sans} fontWeight="600">Mean error: 0.00 | Std dev: 1.40 — convergence confirms network thesis</text>
    </svg>
  );
};

// G18: 27-Year Lifespan
const G18 = () => (
  <svg viewBox="0 0 600 170" style={{ width: "100%", display: "block" }}>
    <line x1="60" y1="70" x2="540" y2="70" stroke={C.light} strokeWidth="1.5"/>
    {[0,5,10,15,20,27,35,50].map((y,i)=>{const x=60+(y/50)*480;return(
      <g key={i}><line x1={x} y1="64" x2={x} y2="76" stroke={C.muted} strokeWidth="0.8"/><text x={x} y="92" textAnchor="middle" fontSize="9" fill={C.muted} fontFamily={F.sans}>{y}y</text></g>
    );})}
    <line x1={60+(27/50)*480} y1="44" x2={60+(27/50)*480} y2="96" stroke={C.red} strokeWidth="3"/>
    <text x={60+(27/50)*480} y="38" textAnchor="middle" fontSize="13" fill={C.red} fontFamily={F.serif} fontWeight="700">27 years</text>
    <text x={60+(27/50)*480} y="110" textAnchor="middle" fontSize="9" fill={C.mid} fontFamily={F.sans}>Median lifespan</text>
    <text x="300" y="135" textAnchor="middle" fontSize="10" fill={C.dark} fontFamily={F.sans}>Death: hyperinflation → expectation collapse → network abandonment</text>
    <text x="300" y="155" textAnchor="middle" fontSize="9" fill={C.accent} fontFamily={F.sans} fontStyle="italic">Protocol death = search function failure</text>
  </svg>
);

// G19: Book Architecture
const G19 = () => (
  <svg viewBox="0 0 600 290" style={{ width: "100%", display: "block" }}>
    {[
      {p:"I",t:"The Nature of Money",ch:"1–4",y:10,c:C.accent,d:"Economy, search, currency history, three states, protocol vs medium"},
      {p:"II",t:"Dimensions of Currency",ch:"6–8",y:62,c:C.blue2,d:"10 dimensions, zero intrinsic value, convergence principle"},
      {p:"III",t:"When Protocols Die",ch:"9–11",y:114,c:C.red,d:"Hyperinflation case studies, 27-year lifespan, crisis protocols"},
      {p:"IV",t:"The Goldilocks Rate",ch:"12–14",y:166,c:C.green,d:"Accidental target, mathematics of stability, why 2% wins"},
      {p:"V",t:"Implications & Futures",ch:"15–17",y:218,c:C.dark,d:"Bitcoin critique, CBDCs, the long evolutionary view"},
    ].map((p,i) => (
      <g key={i}>
        <rect x="40" y={p.y} width="520" height="42" rx="4" fill={C.card} stroke={p.c} strokeWidth="1.5"/>
        <text x="65" y={p.y+18} fontSize="10" fill={p.c} fontFamily={F.serif} fontWeight="700">Part {p.p}</text>
        <text x="120" y={p.y+18} fontSize="12" fill={C.dark} fontFamily={F.serif} fontWeight="700">{p.t}</text>
        <text x="120" y={p.y+33} fontSize="8" fill={C.mid} fontFamily={F.sans}>{p.d}</text>
        <text x="530" y={p.y+24} textAnchor="end" fontSize="10" fill={C.muted} fontFamily={F.sans}>Ch {p.ch}</text>
        {i<4 && <line x1="300" y1={p.y+42} x2="300" y2={p.y+52} stroke={C.light} strokeWidth="1"/>}
      </g>
    ))}
    <text x="300" y="280" textAnchor="middle" fontSize="9" fill={C.accent} fontFamily={F.sans} fontWeight="600">17 chapters · 5 parts · updated to include new Chapter 2: The Search Function</text>
  </svg>
);

// G20: Complete Argument Chain
const G20 = () => (
  <svg viewBox="0 0 600 290" style={{ width: "100%", display: "block" }}>
    {[
      {l:"Trade requires search",d:"Finding counterparty + time + value match",c:C.red},
      {l:"Barter search cost = N²",d:"Scales impossibly with network size",c:C.red},
      {l:"Currency emerges as solution",d:"Relaxes all three constraints simultaneously",c:C.accent},
      {l:"Currency = information protocol",d:"Zero intrinsic value. 100% network belief.",c:C.accent},
      {l:"Positive externalities",d:"More users → more utility → more users (flywheel)",c:C.green},
      {l:"Optimal depreciation ≈ 2%",d:"Keeps tokens flowing without destroying trust",c:C.green},
      {l:"Protocol fitness → convergence",d:"Winner-take-most. Power law. 27yr mortality.",c:C.dark},
    ].map((s,i) => {
      const y = 10 + i * 39;
      return (
        <g key={i}>
          <text x="62" y={y+20} textAnchor="middle" fontSize="12" fill={C.muted} fontFamily={F.sans} fontWeight="700">{i+1}</text>
          <rect x="80" y={y} width="440" height="30" rx="3" fill={C.card} stroke={s.c} strokeWidth="1.2"/>
          <text x="96" y={y+13} fontSize="11" fill={s.c} fontFamily={F.serif} fontWeight="700">{s.l}</text>
          <text x="96" y={y+25} fontSize="8" fill={C.mid} fontFamily={F.sans}>{s.d}</text>
          {i<6 && <line x1="300" y1={y+30} x2="300" y2={y+39} stroke={C.light} strokeWidth="1"/>}
        </g>
      );
    })}
  </svg>
);

// ─── ALL GRAPHICS DATA ────────────────────────────────────────
const ALL = [
  { num: 1, title: "The Triple Coincidence Problem", cat: "A", ch: "New Ch 2 §2.1", Comp: G1, bluf: "Barter demands three simultaneous matches. The probability of all three aligning falls to near-zero at scale." },
  { num: 2, title: "Search Cost Explosion", cat: "A", ch: "New Ch 2 §2.2", Comp: G2, bluf: "Barter search pairs grow as N². Currency links grow as N. At 100 actors: 4,950 pairs vs 100 links." },
  { num: 3, title: "Constraint Relaxation", cat: "A", ch: "New Ch 2 §2.3", Comp: G3, bluf: "Currency relaxes counterparty, time, and value constraints simultaneously. Three rigid requirements become three flexible options." },
  { num: 4, title: "The Emergence Ladder", cat: "B", ch: "New Ch 2 §2.4", Comp: G4, bluf: "Currency is not designed. It emerges through five phase transitions from individual belief to Network Capital." },
  { num: 5, title: "Network State Resolution", cat: "B", ch: "New Ch 2 §2.4", Comp: G5, bluf: "An economy has unresolved value gradients. Currency provides a universal hub that resolves them all." },
  { num: 6, title: "Currency as Pure Information", cat: "B", ch: "New Ch 2 §2.5", Comp: G6, bluf: "A $100 bill costs $0.12 to make. 100% of its value is network information: the belief that others will accept it." },
  { num: 7, title: "Barter vs Currency Search Space", cat: "C", ch: "New Ch 2 §2.3", Comp: G7, bluf: "Barter: fully connected mesh (28 links for 8 nodes). Currency: star topology (8 links). Geometric compression." },
  { num: 8, title: "Transaction Probability Density", cat: "C", ch: "New Ch 2 §2.3", Comp: G8, bluf: "Barter restricts trade to a narrow spike: nearby, now, exact match. Currency broadens the distribution across all dimensions." },
  { num: 9, title: "The Inflation Bargain", cat: "D", ch: "New Ch 2 §2.7", Comp: G9, bluf: "Cost: $0.17/month on $100. Benefit: $28T network with 330M counterparties. The bargain is overwhelming." },
  { num: 10, title: "Net Utility vs Inflation Rate", cat: "D", ch: "Ch 12", Comp: G10, bluf: "Inverted-U curve. Deflation kills flow through hoarding. High inflation kills trust. Peak utility at approximately 2%." },
  { num: 11, title: "The Three Protocol States", cat: "D", ch: "Ch 3", Comp: G11, bluf: "Asset, Currency, Wasting. The inflation rate determines which state dominates. The Goldilocks Rate keeps goods in Currency." },
  { num: 12, title: "Positive Externality Protocols", cat: "E", ch: "New Ch 2 §2.6", Comp: G12, bluf: "Language, currency, TCP/IP: three protocols where more users create more value for all existing users." },
  { num: 13, title: "Metcalfe's Law Applied", cat: "E", ch: "New Ch 2 §2.6", Comp: G13, bluf: "Protocol value scales as N². A village protocol has modest value. A national protocol has immense value. Non-linear." },
  { num: 14, title: "The Currency Flywheel", cat: "E", ch: "New Ch 2 §2.6", Comp: G14, bluf: "More acceptors → more utility → more holders → more stability → more trust → more acceptors. Self-reinforcing." },
  { num: 15, title: "Ten Dimensions of Currency Fitness", cat: "F", ch: "Ch 5", Comp: G15, bluf: "Radar chart: Gold, USD, Bitcoin scored across ten dimensions. Each has a distinctive fitness shape." },
  { num: 16, title: "Winner-Take-Most Distribution", cat: "F", ch: "Ch 7", Comp: G16, bluf: "USD appears in 88% of FX transactions. Power-law distribution, not normal. Network effects concentrate liquidity." },
  { num: 17, title: "M0/Node GDP Convergence", cat: "F", ch: "Ch 7", Comp: G17, bluf: "95 currencies converge to a tight band when normalised by GDP. Mean error: 0.00, std dev: 1.40." },
  { num: 18, title: "The 27-Year Mortality", cat: "F", ch: "Ch 9", Comp: G18, bluf: "Average currency lives 27 years. Death via hyperinflation: expectation collapse, network abandonment." },
  { num: 19, title: "Book Architecture", cat: "G", ch: "Introduction", Comp: G19, bluf: "Five parts, 17 chapters. Updated to include the new Chapter 2: The Search Function." },
  { num: 20, title: "The Complete Argument Chain", cat: "G", ch: "New Ch 2 §2.8", Comp: G20, bluf: "Seven linked propositions from 'trade requires search' to 'fitness drives convergence.' The book in one diagram." },
];

const CATS = [
  { id: "A", label: "The Problem", desc: "Why currency exists", count: 3 },
  { id: "B", label: "Emergence", desc: "What currency is", count: 3 },
  { id: "C", label: "Search Function", desc: "How it works", count: 2 },
  { id: "D", label: "The Bargain", desc: "Why accept inflation", count: 3 },
  { id: "E", label: "Externalities", desc: "Why it scales", count: 3 },
  { id: "F", label: "Dimensions", desc: "What matters", count: 4 },
  { id: "G", label: "Book Map", desc: "Where it fits", count: 2 },
];

// ─── MAIN ─────────────────────────────────────────────────────
export default function AllGraphics() {
  const [cat, setCat] = useState("A");
  const [open, setOpen] = useState(null);
  const [showAll, setShowAll] = useState(false);
  const items = showAll ? ALL : ALL.filter(g => g.cat === cat);

  return (
    <div style={{ fontFamily: F.sans, background: C.bg, minHeight: "100vh", padding: "28px 16px" }}>
      <div style={{ maxWidth: 740, margin: "0 auto" }}>
        {/* Header */}
        <div style={{ fontSize: 10, letterSpacing: 3, color: C.muted, fontWeight: 600, textTransform: "uppercase" }}>The Goldilocks Rate</div>
        <div style={{ fontSize: 24, fontWeight: 700, fontFamily: F.serif, color: C.dark, marginTop: 4, lineHeight: 1.2 }}>20 Publication Graphics</div>
        <div style={{ fontSize: 13, color: C.mid, marginTop: 6, lineHeight: 1.6, maxWidth: 600 }}>
          Currency as network search resolution. Seven argument categories, mapped to 17 book chapters. Click any card to expand the graphic.
        </div>

        {/* Controls */}
        <div style={{ display: "flex", alignItems: "center", gap: 8, marginTop: 20, flexWrap: "wrap" }}>
          <button onClick={() => { setShowAll(false); setCat("A"); setOpen(null); }}
            style={{ padding: "6px 12px", fontSize: 11, fontFamily: F.sans, background: !showAll ? C.accent : C.pale, color: !showAll ? "#fff" : C.mid, border: "none", borderRadius: 4, cursor: "pointer", fontWeight: 600 }}>
            By Category
          </button>
          <button onClick={() => { setShowAll(true); setOpen(null); }}
            style={{ padding: "6px 12px", fontSize: 11, fontFamily: F.sans, background: showAll ? C.accent : C.pale, color: showAll ? "#fff" : C.mid, border: "none", borderRadius: 4, cursor: "pointer", fontWeight: 600 }}>
            All 20
          </button>
        </div>

        {!showAll && (
          <div style={{ display: "flex", gap: 0, marginTop: 12, borderBottom: `1px solid ${C.light}`, overflowX: "auto" }}>
            {CATS.map(c => (
              <button key={c.id} onClick={() => { setCat(c.id); setOpen(null); }}
                style={{ padding: "8px 12px", fontSize: 11, fontFamily: F.sans, cursor: "pointer", background: "none", border: "none",
                  borderBottom: cat === c.id ? `2px solid ${C.accent}` : "2px solid transparent",
                  color: cat === c.id ? C.dark : C.mid, fontWeight: cat === c.id ? 600 : 400, whiteSpace: "nowrap", marginBottom: -1 }}>
                {c.id}. {c.label} <span style={{ fontSize: 9, color: C.muted }}>({c.count})</span>
              </button>
            ))}
          </div>
        )}

        {/* Cards */}
        <div style={{ marginTop: 16, display: "flex", flexDirection: "column", gap: 14 }}>
          {items.map(g => {
            const isOpen = open === g.num;
            return (
              <div key={g.num} onClick={() => setOpen(isOpen ? null : g.num)}
                style={{ background: C.card, border: `1px solid ${isOpen ? C.accent : C.light}`, borderRadius: 5, padding: 20, cursor: "pointer", transition: "border-color 0.15s" }}>
                <div style={{ display: "flex", alignItems: "baseline", gap: 10, marginBottom: 5 }}>
                  <span style={{ fontSize: 20, fontFamily: F.serif, fontWeight: 700, color: C.accent, lineHeight: 1 }}>{g.num}</span>
                  <span style={{ fontSize: 15, fontFamily: F.serif, fontWeight: 700, color: C.dark }}>{g.title}</span>
                </div>
                <div style={{ display: "flex", gap: 6, marginBottom: 8, flexWrap: "wrap" }}>
                  <Tag>{g.ch}</Tag>
                  <Tag color={C.muted}>Cat {g.cat}</Tag>
                </div>
                <div style={{ fontSize: 12, color: C.dark, lineHeight: 1.65, fontFamily: F.sans }}>{g.bluf}</div>
                {isOpen && (
                  <div style={{ marginTop: 16, paddingTop: 16, borderTop: `1px solid ${C.light}` }}>
                    <g.Comp />
                  </div>
                )}
                {!isOpen && <div style={{ marginTop: 6, fontSize: 10, color: C.muted }}>Click to expand</div>}
              </div>
            );
          })}
        </div>

        {/* Footer */}
        <div style={{ marginTop: 32, paddingTop: 16, borderTop: `1px solid ${C.light}`, fontSize: 10, color: C.muted, lineHeight: 1.6 }}>
          Sources: Network Capital (SSRN 3281845) · The Goldilocks Rate (working paper) · BIS Triennial Survey 2022 · Federal Reserve · World Bank<br/>
          20 MECE graphics: Problem (3) · Emergence (3) · Search (2) · Bargain (3) · Externalities (3) · Dimensions (4) · Book Map (2)
        </div>
      </div>
    </div>
  );
}
