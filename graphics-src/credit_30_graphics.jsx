import { useState } from "react";

// ─── DESIGN TOKENS ──────────────────────────────────────────
const C = {
  bg:"#FAFAF8",card:"#FFFFFF",dk:"#141414",md:"#5C5C5C",lt:"#E4E4E0",
  ac:"#2B5A82",gn:"#2D6A4F",rd:"#B83A2A",am:"#A37B00",
  b2:"#4388B5",pl:"#F2F2EE",mu:"#8E8E88",vi:"#F7F7F5",
  tl:"#1A6B5C",or:"#C27022",pu:"#6B3FA0"
};
const F={s:"Georgia,serif",n:"'Helvetica Neue',Helvetica,Arial,sans-serif"};
const Tag=({children,color=C.ac})=><span style={{fontSize:9,fontFamily:F.n,fontWeight:600,color,background:`${color}11`,padding:"2px 6px",borderRadius:3,letterSpacing:.5}}>{children}</span>;

// ══════════════════════════════════════════════════════════════
// 30 GRAPHICS — organised by 8 MECE expert perspectives
// ══════════════════════════════════════════════════════════════

// ─── A. EMERGENCE EXPERT (1-5) ──────────────────────────────
const G1=()=>(
<svg viewBox="0 0 600 180" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Currency → Credit: The Emergence Sequence</text>
{[{x:60,l:"Barter",d:"Direct exchange",c:C.rd},{x:180,l:"Commodity $",d:"Redemption utility > 0",c:C.am},{x:300,l:"Fiat $",d:"Redemption ≈ 0",c:C.ac},{x:420,l:"Credit",d:"Forward claim on flow",c:C.gn},{x:540,l:"Derivatives",d:"Claims on claims",c:C.pu}].map((s,i)=>(
<g key={i}><rect x={s.x-50} y="32" width="100" height="50" rx="4" fill={C.card} stroke={s.c} strokeWidth="1.5"/>
<text x={s.x} y="53" textAnchor="middle" fontSize="11" fill={s.c} fontFamily={F.s} fontWeight="700">{s.l}</text>
<text x={s.x} y="72" textAnchor="middle" fontSize="8" fill={C.md} fontFamily={F.n}>{s.d}</text>
{i<4&&<line x1={s.x+52} y1="57" x2={s.x+68} y2="57" stroke={C.lt} strokeWidth="1" markerEnd="url(#a1)"/>}</g>
))}
<defs><marker id="a1" markerWidth="6" markerHeight="4" refX="6" refY="2" orient="auto"><path d="M0,0 L6,2 L0,4" fill={C.lt}/></marker></defs>
<rect x="40" y="100" width="520" height="22" rx="2" fill={C.pl}/>
<text x="50" y="115" fontSize="9" fill={C.rd} fontFamily={F.n} fontWeight="600">High redemption utility</text>
<text x="540" y="115" textAnchor="end" fontSize="9" fill={C.gn} fontFamily={F.n} fontWeight="600">Zero redemption, 100% network belief</text>
{/* gradient bar */}
<rect x="50" y="130" width="500" height="6" rx="3" fill="url(#grad1)"/>
<defs><linearGradient id="grad1"><stop offset="0%" stopColor={C.rd}/><stop offset="50%" stopColor={C.ac}/><stop offset="100%" stopColor={C.gn}/></linearGradient></defs>
<text x="300" y="160" textAnchor="middle" fontSize="9" fill={C.mu} fontFamily={F.n} fontStyle="italic">As redemption utility → 0, network information → 100%. Credit emerges when belief in future flow is strong enough to trade against.</text>
</svg>);

const G2=()=>(
<svg viewBox="0 0 600 200" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Credit: Future Network Flow Brought Forward</text>
{/* Timeline */}
<line x1="80" y1="80" x2="520" y2="80" stroke={C.lt} strokeWidth="1.5"/>
<circle cx="200" cy="80" r="5" fill={C.ac}/><text x="200" y="72" textAnchor="middle" fontSize="9" fill={C.ac} fontFamily={F.n} fontWeight="600">Today</text>
<circle cx="420" cy="80" r="5" fill={C.gn}/><text x="420" y="72" textAnchor="middle" fontSize="9" fill={C.gn} fontFamily={F.n} fontWeight="600">Future</text>
{/* Without credit */}
<rect x="100" y="100" width="200" height="32" rx="3" fill={C.pl} stroke={C.lt}/>
<text x="200" y="120" textAnchor="middle" fontSize="9" fill={C.rd} fontFamily={F.n}>Without credit: wait 20yrs, then build</text>
{/* With credit arrow */}
<path d="M420,95 C380,95 280,95 200,95" fill="none" stroke={C.gn} strokeWidth="2" strokeDasharray="4,3" markerEnd="url(#a2)"/>
<defs><marker id="a2" markerWidth="6" markerHeight="4" refX="6" refY="2" orient="auto"><path d="M0,0 L6,2 L0,4" fill={C.gn}/></marker></defs>
<text x="310" y="92" textAnchor="middle" fontSize="8" fill={C.gn} fontFamily={F.n} fontWeight="600">Credit pulls future flow → present</text>
<rect x="100" y="140" width="200" height="32" rx="3" fill="#E8F5E9" stroke={C.gn}/>
<text x="200" y="160" textAnchor="middle" fontSize="9" fill={C.gn} fontFamily={F.n}>With credit: build now, repay from output</text>
<text x="300" y="192" textAnchor="middle" fontSize="9" fill={C.mu} fontFamily={F.n} fontStyle="italic">Credit = expectation that future network utility will repay present allocation</text>
</svg>);

const G3=()=>(
<svg viewBox="0 0 600 200" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Redemption Utility Decay</text>
<line x1="80" y1="160" x2="520" y2="160" stroke={C.lt} strokeWidth="1"/>
<line x1="80" y1="30" x2="80" y2="160" stroke={C.lt} strokeWidth="1"/>
<text x="300" y="185" textAnchor="middle" fontSize="9" fill={C.mu} fontFamily={F.n}>Protocol maturity →</text>
<text x="40" y="95" textAnchor="middle" fontSize="9" fill={C.mu} fontFamily={F.n} transform="rotate(-90,40,95)">Redemption utility</text>
<path d={`M80,50 Q200,52 280,120 Q340,148 520,155`} fill="none" stroke={C.rd} strokeWidth="2.5"/>
<path d={`M80,155 Q200,153 280,90 Q340,55 520,42`} fill="none" stroke={C.gn} strokeWidth="2.5"/>
<text x="530" y="155" fontSize="9" fill={C.rd} fontFamily={F.n}>Redemption R → 0</text>
<text x="530" y="45" fontSize="9" fill={C.gn} fontFamily={F.n}>Network N → max</text>
{[{x:120,l:"Cattle"},{x:200,l:"Gold coin"},{x:300,l:"Paper note"},{x:400,l:"Fiat $"},{x:480,l:"Credit"}].map((m,i)=>(
<g key={i}><line x1={m.x} y1="157" x2={m.x} y2="163" stroke={C.mu} strokeWidth=".8"/><text x={m.x} y="175" textAnchor="middle" fontSize="8" fill={C.md} fontFamily={F.n}>{m.l}</text></g>))}
<text x="300" y="196" textAnchor="middle" fontSize="8" fill={C.ac} fontFamily={F.n} fontWeight="600">P = MAX[R, N+S] — Network Capital formula. As R decays, N dominates value.</text>
</svg>);

const G4=()=>(
<svg viewBox="0 0 600 200" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">The Credit Multiplier on Network Flow</text>
{/* Base flow */}
<rect x="50" y="40" width="200" height="55" rx="4" fill={C.pl} stroke={C.lt}/>
<text x="150" y="60" textAnchor="middle" fontSize="11" fill={C.ac} fontFamily={F.s} fontWeight="700">M0 Base</text>
<text x="150" y="78" textAnchor="middle" fontSize="9" fill={C.md} fontFamily={F.n}>Physical currency: ~$2.3T</text>
{/* Credit expansion */}
<rect x="300" y="30" width="260" height="75" rx="4" fill="#E8F5E9" stroke={C.gn}/>
<text x="430" y="52" textAnchor="middle" fontSize="11" fill={C.gn} fontFamily={F.s} fontWeight="700">M0 + Credit = M2</text>
<text x="430" y="70" textAnchor="middle" fontSize="9" fill={C.md} fontFamily={F.n}>Deposits + credit: ~$21T</text>
<text x="430" y="90" textAnchor="middle" fontSize="9" fill={C.gn} fontFamily={F.n} fontWeight="600">~9× multiplier on base</text>
<line x1="255" y1="67" x2="295" y2="67" stroke={C.gn} strokeWidth="2" markerEnd="url(#a3)"/>
<defs><marker id="a3" markerWidth="6" markerHeight="4" refX="6" refY="2" orient="auto"><path d="M0,0 L6,2 L0,4" fill={C.gn}/></marker></defs>
{/* Flow comparison */}
<rect x="50" y="120" width="80" height="50" rx="3" fill={C.ac} opacity=".15"/><text x="90" y="150" textAnchor="middle" fontSize="10" fill={C.ac} fontFamily={F.n} fontWeight="600">1× flow</text>
<rect x="300" y="120" width="260" height="50" rx="3" fill={C.gn} opacity=".1"/><text x="430" y="150" textAnchor="middle" fontSize="10" fill={C.gn} fontFamily={F.n} fontWeight="600">~9× flow capacity</text>
<text x="300" y="192" textAnchor="middle" fontSize="9" fill={C.mu} fontFamily={F.n} fontStyle="italic">Credit multiplies effective currency supply, enabling flow rates that physical money alone cannot support</text>
</svg>);

const G5=()=>(
<svg viewBox="0 0 600 220" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Credit Emergence Conditions</text>
{[{l:"Stable protocol",d:"Low inflation, trusted issuer",y:40,c:C.ac},
{l:"Network maturity",d:"High node count, dense topology",y:78,c:C.ac},
{l:"Expectations alignment",d:"Creditors & debtors agree on future flow",y:116,c:C.gn},
{l:"Legal enforcement",d:"Contracts enforceable across time",y:154,c:C.gn}].map((s,i)=>(
<g key={i}><rect x="60" y={s.y} width="230" height="30" rx="3" fill={C.card} stroke={s.c} strokeWidth="1.2"/>
<text x="175" y={s.y+19} textAnchor="middle" fontSize="10" fill={s.c} fontFamily={F.s} fontWeight="700">{s.l}</text>
<rect x="310" y={s.y} width="230" height="30" rx="3" fill={C.pl}/>
<text x="425" y={s.y+19} textAnchor="middle" fontSize="9" fill={C.md} fontFamily={F.n}>{s.d}</text></g>))}
<text x="300" y="205" textAnchor="middle" fontSize="9" fill={C.ac} fontFamily={F.n} fontWeight="600">All four must hold. Remove any one → credit contracts or fails to emerge.</text>
</svg>);

// ─── B. NETWORK TOPOLOGY EXPERT (6-10) ──────────────────────
const G6=()=>{
const n=[[80,80],[130,55],[110,115],[160,90],[190,65],[140,130]];
const a=[[380,80],[430,55],[410,115],[460,90],[490,65],[440,130]];
return(<svg viewBox="0 0 600 180" style={{width:"100%"}}>
<text x="150" y="22" textAnchor="middle" fontSize="10" fill={C.rd} fontFamily={F.s} fontWeight="700">Cash-only network</text>
<text x="450" y="22" textAnchor="middle" fontSize="10" fill={C.gn} fontFamily={F.s} fontWeight="700">Credit-enhanced network</text>
{/* Left: sparse */}
{n.map(([x,y],i)=><circle key={`l${i}`} cx={x} cy={y} r="8" fill={C.pl} stroke={C.ac} strokeWidth="1.2"/>)}
{[[0,1],[1,3],[2,3],[3,4],[2,5]].map(([a2,b],i)=><line key={`ll${i}`} x1={n[a2][0]} y1={n[a2][1]} x2={n[b][0]} y2={n[b][1]} stroke={C.ac} strokeWidth=".8" opacity=".4"/>)}
<text x="150" y="155" textAnchor="middle" fontSize="9" fill={C.md} fontFamily={F.n}>5 edges. Trades happen only at match.</text>
{/* Right: dense with time bridges */}
{a.map(([x,y],i)=><circle key={`r${i}`} cx={x} cy={y} r="8" fill={C.pl} stroke={C.gn} strokeWidth="1.2"/>)}
{[[0,1],[1,3],[2,3],[3,4],[2,5],[0,3],[1,4],[0,5],[4,5],[1,2],[0,4],[2,4],[3,5]].map(([a2,b],i)=><line key={`rl${i}`} x1={a[a2][0]} y1={a[a2][1]} x2={a[b][0]} y2={a[b][1]} stroke={i>4?C.gn:C.ac} strokeWidth={i>4?".8":".8"} strokeDasharray={i>4?"3,2":"none"} opacity={i>4?.5:.4}/>)}
<text x="450" y="155" textAnchor="middle" fontSize="9" fill={C.md} fontFamily={F.n}>13 edges. Credit adds time bridges (dashed).</text>
<text x="300" y="175" textAnchor="middle" fontSize="9" fill={C.gn} fontFamily={F.n} fontWeight="600">Credit = temporal edges connecting present nodes to future network states</text>
</svg>);};

const G7=()=>(
<svg viewBox="0 0 600 170" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">The Factory Example: 20 Years Saved vs Financed Now</text>
{/* Save path */}
<rect x="40" y="38" width="520" height="48" rx="4" fill="#FEF5E7" stroke={C.am}/>
<text x="55" y="58" fontSize="10" fill={C.am} fontFamily={F.s} fontWeight="700">Save → Build</text>
{Array.from({length:20},(_,i)=><rect key={i} x={55+i*24} y="68" width="20" height="8" rx="1" fill={C.am} opacity={.15+i*.04}/>)}
<text x="545" y="78" textAnchor="end" fontSize="8" fill={C.am} fontFamily={F.n}>Factory built in year 20</text>
{/* Credit path */}
<rect x="40" y="100" width="520" height="48" rx="4" fill="#E8F5E9" stroke={C.gn}/>
<text x="55" y="120" fontSize="10" fill={C.gn} fontFamily={F.s} fontWeight="700">Finance → Build → Repay</text>
<rect x="55" y="130" width="60" height="8" rx="1" fill={C.gn}/>
<text x="120" y="138" fontSize="7" fill={C.gn} fontFamily={F.n}>Built yr 1</text>
{Array.from({length:19},(_,i)=><rect key={i} x={130+i*23} y="130" width="19" height="8" rx="1" fill={C.gn} opacity={.6-i*.02}/>)}
<text x="545" y="138" textAnchor="end" fontSize="8" fill={C.gn} fontFamily={F.n}>Repaid by year 20</text>
<text x="300" y="165" textAnchor="middle" fontSize="9" fill={C.gn} fontFamily={F.n} fontWeight="600">Credit creates 19 years of additional network flow from the factory's output</text>
</svg>);

const G8=()=>(
<svg viewBox="0 0 600 180" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Credit/GDP Ratio: Growing Temporal Leverage</text>
<line x1="80" y1="145" x2="520" y2="145" stroke={C.lt} strokeWidth="1"/>
<line x1="80" y1="30" x2="80" y2="145" stroke={C.lt} strokeWidth="1"/>
<text x="300" y="172" textAnchor="middle" fontSize="9" fill={C.mu} fontFamily={F.n}>1950 → 2024</text>
<text x="40" y="88" textAnchor="middle" fontSize="9" fill={C.mu} fontFamily={F.n} transform="rotate(-90,40,88)">Private Credit / GDP (%)</text>
<path d={`M80,130 Q150,125 200,115 Q280,100 350,80 Q420,58 480,45 L520,42`} fill="none" stroke={C.ac} strokeWidth="2.5"/>
{[{x:80,l:"~50%",y:"1950"},{x:200,l:"~80%",y:"1970"},{x:350,l:"~120%",y:"1995"},{x:520,l:"~160%",y:"2024"}].map((m,i)=>(
<g key={i}><circle cx={m.x} cy={130-i*25} r="3" fill={C.ac}/>
<text x={m.x} y={118-i*25} textAnchor="middle" fontSize="8" fill={C.ac} fontFamily={F.n} fontWeight="600">{m.l}</text>
<text x={m.x} y="158" textAnchor="middle" fontSize="8" fill={C.mu} fontFamily={F.n}>{m.y}</text></g>))}
<text x="300" y="180" textAnchor="middle" fontSize="8" fill={C.mu} fontFamily={F.n} fontStyle="italic">Source: BIS. Advanced economies. Credit claims now exceed annual GDP by 60%.</text>
</svg>);

const G9=()=>(
<svg viewBox="0 0 600 180" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Network Flow Velocity: Cash vs Credit-Enhanced</text>
<line x1="80" y1="140" x2="520" y2="140" stroke={C.lt} strokeWidth="1"/>
<line x1="80" y1="30" x2="80" y2="140" stroke={C.lt} strokeWidth="1"/>
<path d={`M80,120 L180,115 L280,110 L380,105 L480,100 L520,98`} fill="none" stroke={C.rd} strokeWidth="2" strokeDasharray="4,3"/>
<path d={`M80,120 L180,100 L280,75 L380,55 L480,42 L520,38`} fill="none" stroke={C.gn} strokeWidth="2.5"/>
<text x="530" y="100" fontSize="9" fill={C.rd} fontFamily={F.n}>Cash only</text>
<text x="530" y="40" fontSize="9" fill={C.gn} fontFamily={F.n}>+ Credit</text>
<text x="400" y="72" fontSize="8" fill={C.gn} fontFamily={F.n} fontStyle="italic">Credit multiplies transactions</text>
<text x="300" y="165" textAnchor="middle" fontSize="9" fill={C.ac} fontFamily={F.n} fontWeight="600">Credit-enhanced networks transact 5-10× more volume than base money alone</text>
</svg>);

const G10=()=>(
<svg viewBox="0 0 600 200" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Good Credit vs Bad Credit</text>
{[{l:"Productive credit",items:["Factory financing","Infrastructure","Education loans","R&D investment"],c:C.gn,x:150,icon:"Generates output > cost"},
{l:"Speculative credit",items:["Asset price bets","Leveraged buyouts","Margin loans","Crypto leverage"],c:C.rd,x:450,icon:"Generates no new flow"}].map((s,i)=>(
<g key={i}><rect x={s.x-120} y="32" width="240" height="140" rx="5" fill={C.card} stroke={s.c} strokeWidth="1.5"/>
<text x={s.x} y="54" textAnchor="middle" fontSize="12" fill={s.c} fontFamily={F.s} fontWeight="700">{s.l}</text>
{s.items.map((t,j)=><text key={j} x={s.x} y={74+j*16} textAnchor="middle" fontSize="9" fill={C.md} fontFamily={F.n}>{t}</text>)}
<text x={s.x} y="155" textAnchor="middle" fontSize="9" fill={s.c} fontFamily={F.n} fontWeight="600" fontStyle="italic">{s.icon}</text></g>))}
<text x="300" y="192" textAnchor="middle" fontSize="9" fill={C.ac} fontFamily={F.n} fontWeight="600">Good credit creates future flow to repay itself. Bad credit just redistributes claims.</text>
</svg>);

// ─── C. FLOW DYNAMICS EXPERT (11-15) ────────────────────────
const G11=()=>(
<svg viewBox="0 0 600 180" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">The Credit Cycle</text>
{[{l:"Recovery",d:"Cautious lending",c:C.gn,x:80},{l:"Expansion",d:"Rising confidence",c:C.tl,x:200},{l:"Euphoria",d:"Excess leverage",c:C.am,x:320},{l:"Crisis",d:"Expectations collapse",c:C.rd,x:440},{l:"Resolution",d:"One of four paths",c:C.ac,x:560}].map((s,i)=>(
<g key={i}><rect x={s.x-50} y="32" width="100" height="50" rx="4" fill={C.card} stroke={s.c} strokeWidth="1.5"/>
<text x={s.x} y="52" textAnchor="middle" fontSize="10" fill={s.c} fontFamily={F.s} fontWeight="700">{s.l}</text>
<text x={s.x} y="70" textAnchor="middle" fontSize="8" fill={C.md} fontFamily={F.n}>{s.d}</text>
{i<4&&<line x1={s.x+52} y1="57" x2={s.x+68} y2="57" stroke={C.lt} strokeWidth="1" markerEnd="url(#a4)"/>}</g>))}
<defs><marker id="a4" markerWidth="6" markerHeight="4" refX="6" refY="2" orient="auto"><path d="M0,0 L6,2 L0,4" fill={C.lt}/></marker></defs>
{/* Sine wave underneath */}
<path d={`M60,130 Q140,100 200,100 Q280,100 320,130 Q380,160 440,160 Q500,160 560,130`} fill="none" stroke={C.ac} strokeWidth="1.5"/>
<line x1="60" y1="130" x2="580" y2="130" stroke={C.lt} strokeWidth=".5" strokeDasharray="3,3"/>
<text x="200" y="96" textAnchor="middle" fontSize="8" fill={C.gn} fontFamily={F.n}>Credit above trend</text>
<text x="440" y="172" textAnchor="middle" fontSize="8" fill={C.rd} fontFamily={F.n}>Credit below trend</text>
</svg>);

const G12=()=>(
<svg viewBox="0 0 600 170" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Credit as Currency Supply/Demand Shifter</text>
{/* Supply-demand diagram */}
<line x1="100" y1="140" x2="500" y2="140" stroke={C.lt} strokeWidth="1"/>
<line x1="100" y1="30" x2="100" y2="140" stroke={C.lt} strokeWidth="1"/>
<text x="300" y="158" textAnchor="middle" fontSize="9" fill={C.mu} fontFamily={F.n}>Effective currency quantity</text>
<text x="60" y="85" textAnchor="middle" fontSize="9" fill={C.mu} fontFamily={F.n} transform="rotate(-90,60,85)">Interest rate</text>
{/* Original supply */}
<line x1="200" y1="35" x2="200" y2="135" stroke={C.ac} strokeWidth="2"/>
<text x="200" y="148" textAnchor="middle" fontSize="8" fill={C.ac} fontFamily={F.n}>M0</text>
{/* Credit-expanded supply */}
<line x1="380" y1="35" x2="380" y2="135" stroke={C.gn} strokeWidth="2" strokeDasharray="4,3"/>
<text x="380" y="148" textAnchor="middle" fontSize="8" fill={C.gn} fontFamily={F.n}>M0 + Credit</text>
<path d="M200,38 L380,38" fill="none" stroke={C.gn} strokeWidth="1" markerEnd="url(#a5)"/>
<text x="290" y="32" textAnchor="middle" fontSize="8" fill={C.gn} fontFamily={F.n} fontWeight="600">Credit expansion</text>
<defs><marker id="a5" markerWidth="6" markerHeight="4" refX="6" refY="2" orient="auto"><path d="M0,0 L6,2 L0,4" fill={C.gn}/></marker></defs>
{/* Demand curve */}
<line x1="140" y1="40" x2="460" y2="130" stroke={C.rd} strokeWidth="1.5"/>
<text x="470" y="130" fontSize="8" fill={C.rd} fontFamily={F.n}>Demand</text>
</svg>);

const G13=()=>(
<svg viewBox="0 0 600 180" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">The Expectations Gap</text>
<line x1="80" y1="145" x2="520" y2="145" stroke={C.lt} strokeWidth="1"/>
<line x1="80" y1="30" x2="80" y2="145" stroke={C.lt} strokeWidth="1"/>
<path d={`M80,130 Q200,90 300,55 Q380,35 480,30`} fill="none" stroke={C.gn} strokeWidth="2"/>
<text x="490" y="32" fontSize="9" fill={C.gn} fontFamily={F.n}>Credit claims</text>
<path d={`M80,130 Q200,105 300,85 Q380,70 480,60`} fill="none" stroke={C.ac} strokeWidth="2"/>
<text x="490" y="62" fontSize="9" fill={C.ac} fontFamily={F.n}>Actual future flow</text>
{/* Gap annotation */}
<line x1="400" y1="38" x2="400" y2="65" stroke={C.rd} strokeWidth="1.5"/>
<text x="408" y="55" fontSize="9" fill={C.rd} fontFamily={F.n} fontWeight="700">Gap</text>
<rect x="320" y="100" width="180" height="35" rx="3" fill="#FEF5E7" stroke={C.am}/>
<text x="410" y="115" textAnchor="middle" fontSize="8" fill={C.am} fontFamily={F.n}>When gap grows too large:</text>
<text x="410" y="128" textAnchor="middle" fontSize="8" fill={C.rd} fontFamily={F.n} fontWeight="600">credit crisis inevitable</text>
<text x="300" y="172" textAnchor="middle" fontSize="9" fill={C.mu} fontFamily={F.n} fontStyle="italic">Crisis = the moment when claimed future flow provably exceeds deliverable future flow</text>
</svg>);

const G14=()=>(
<svg viewBox="0 0 600 180" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Minsky Progression: Hedge → Speculative → Ponzi</text>
{[{l:"Hedge",d:"Income covers principal + interest",pct:"60%",c:C.gn,x:120},
{l:"Speculative",d:"Income covers interest only",pct:"30%",c:C.am,x:300},
{l:"Ponzi",d:"Income covers neither — needs appreciation",pct:"10%",c:C.rd,x:480}].map((s,i)=>(
<g key={i}><rect x={s.x-85} y="32" width="170" height="68" rx="4" fill={C.card} stroke={s.c} strokeWidth="1.5"/>
<text x={s.x} y="52" textAnchor="middle" fontSize="12" fill={s.c} fontFamily={F.s} fontWeight="700">{s.l}</text>
<text x={s.x} y="68" textAnchor="middle" fontSize="9" fill={C.md} fontFamily={F.n}>{s.d}</text>
<text x={s.x} y="88" textAnchor="middle" fontSize="10" fill={s.c} fontFamily={F.n} fontWeight="600">~{s.pct} of credit</text>
{i<2&&<line x1={s.x+88} y1="66" x2={s.x+108} y2="66" stroke={C.lt} strokeWidth="1" markerEnd="url(#a6)"/>}</g>))}
<defs><marker id="a6" markerWidth="6" markerHeight="4" refX="6" refY="2" orient="auto"><path d="M0,0 L6,2 L0,4" fill={C.lt}/></marker></defs>
<text x="300" y="122" textAnchor="middle" fontSize="9" fill={C.rd} fontFamily={F.n} fontWeight="600">During expansion, credit quality drifts right. The Ponzi share grows silently.</text>
<rect x="80" y="135" width="440" height="6" rx="3" fill="url(#grad2)"/>
<defs><linearGradient id="grad2"><stop offset="0%" stopColor={C.gn}/><stop offset="60%" stopColor={C.am}/><stop offset="100%" stopColor={C.rd}/></linearGradient></defs>
<text x="80" y="158" fontSize="8" fill={C.gn} fontFamily={F.n}>Safe</text>
<text x="520" y="158" textAnchor="end" fontSize="8" fill={C.rd} fontFamily={F.n}>Fragile</text>
</svg>);

const G15=()=>(
<svg viewBox="0 0 600 180" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Credit Quality Spectrum</text>
{[{l:"Secured productive",ex:"Factory mortgage",risk:"Low",c:C.gn,x:80},
{l:"Unsecured productive",ex:"Business line of credit",risk:"Med",c:C.tl,x:200},
{l:"Secured speculative",ex:"Margin loan",risk:"Med-High",c:C.am,x:320},
{l:"Unsecured speculative",ex:"Crypto leverage",risk:"Extreme",c:C.rd,x:440}].map((s,i)=>(
<g key={i}><rect x={s.x-48} y="32" width="96" height="100" rx="4" fill={C.card} stroke={s.c} strokeWidth="1.2"/>
<text x={s.x} y="50" textAnchor="middle" fontSize="9" fill={s.c} fontFamily={F.s} fontWeight="700">{s.l}</text>
<text x={s.x} y="68" textAnchor="middle" fontSize="8" fill={C.md} fontFamily={F.n}>{s.ex}</text>
<text x={s.x} y="118" textAnchor="middle" fontSize="8" fill={s.c} fontFamily={F.n} fontWeight="600">Risk: {s.risk}</text></g>))}
<rect x="60" y="145" width="400" height="6" rx="3" fill="url(#grad3)"/>
<defs><linearGradient id="grad3"><stop offset="0%" stopColor={C.gn}/><stop offset="100%" stopColor={C.rd}/></linearGradient></defs>
<text x="60" y="165" fontSize="8" fill={C.gn} fontFamily={F.n}>Adds network flow</text>
<text x="460" y="165" textAnchor="end" fontSize="8" fill={C.rd} fontFamily={F.n}>Redistributes claims only</text>
</svg>);

// ─── D. WRIGHT'S LAW EXPERT (16-19) ────────────────────────
const G16=()=>(
<svg viewBox="0 0 600 200" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Wright's Law: Cost Falls with Cumulative Production</text>
<line x1="80" y1="165" x2="520" y2="165" stroke={C.lt} strokeWidth="1"/>
<line x1="80" y1="30" x2="80" y2="165" stroke={C.lt} strokeWidth="1"/>
<text x="300" y="190" textAnchor="middle" fontSize="9" fill={C.mu} fontFamily={F.n}>Cumulative units produced (log scale)</text>
<text x="40" y="98" textAnchor="middle" fontSize="9" fill={C.mu} fontFamily={F.n} transform="rotate(-90,40,98)">Cost per unit (log)</text>
<path d={`M90,50 ${Array.from({length:50},(_,i)=>{const t=i/49;return`L${90+t*420},${50+t**.35*110}`;}).join(' ')}`} fill="none" stroke={C.tl} strokeWidth="2.5"/>
<text x="400" y="148" fontSize="9" fill={C.tl} fontFamily={F.n} fontWeight="600">Each doubling → ~20% cost reduction</text>
{[{l:"Solar PV",x:200,y:85},{l:"Lithium batteries",x:320,y:115},{l:"Semiconductors",x:440,y:140}].map((m,i)=>(
<g key={i}><circle cx={m.x} cy={m.y} r="3" fill={C.tl}/>
<text x={m.x+8} y={m.y+4} fontSize="8" fill={C.md} fontFamily={F.n}>{m.l}</text></g>))}
</svg>);

const G17=()=>(
<svg viewBox="0 0 600 170" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Innovation as Non-Limiting Growth Factor</text>
{[{l:"Fixed resources",d:"Land, labour, raw materials",sub:"Limiting factor — finite",c:C.rd,x:150},
{l:"Innovation (Wright's Law)",d:"Efficiency doubles → cost halves",sub:"Non-limiting — unbounded",c:C.gn,x:450}].map((s,i)=>(
<g key={i}><rect x={s.x-120} y="32" width="240" height="90" rx="5" fill={C.card} stroke={s.c} strokeWidth="1.5"/>
<text x={s.x} y="55" textAnchor="middle" fontSize="12" fill={s.c} fontFamily={F.s} fontWeight="700">{s.l}</text>
<text x={s.x} y="75" textAnchor="middle" fontSize="9" fill={C.md} fontFamily={F.n}>{s.d}</text>
<text x={s.x} y="108" textAnchor="middle" fontSize="9" fill={s.c} fontFamily={F.n} fontWeight="600" fontStyle="italic">{s.sub}</text></g>))}
<text x="300" y="150" textAnchor="middle" fontSize="9" fill={C.ac} fontFamily={F.n} fontWeight="600">Network flow drives production volume → production volume drives cost reduction → more flow</text>
<text x="300" y="165" textAnchor="middle" fontSize="8" fill={C.mu} fontFamily={F.n} fontStyle="italic">Wright's Law is inherently deflationary: more output per unit of input, forever.</text>
</svg>);

const G18=()=>(
<svg viewBox="0 0 600 180" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">The Productivity-Inflation Offset</text>
{/* Stacked bars showing components */}
{[{yr:"1960",p:1.5,i:1.5},{yr:"1980",p:1.8,i:6},{yr:"2000",p:2.5,i:2.2},{yr:"2024",p:3,i:2.8}].map((d,idx)=>{
const x=120+idx*120;const scale=12;
return(<g key={idx}>
<rect x={x-25} y={140-d.p*scale} width="50" height={d.p*scale} rx="2" fill={C.gn} opacity=".6"/>
<rect x={x-25} y={140-d.p*scale-(d.i-d.p)*scale} width="50" height={Math.abs(d.i-d.p)*scale} rx="2" fill={d.i>d.p?C.rd:C.gn} opacity=".3"/>
<text x={x} y="158" textAnchor="middle" fontSize="9" fill={C.md} fontFamily={F.n}>{d.yr}</text>
<text x={x} y={140-d.p*scale-4} textAnchor="middle" fontSize="7" fill={C.gn} fontFamily={F.n}>+{d.p}% prod</text>
</g>);})}
<line x1="80" y1="140" x2="560" y2="140" stroke={C.lt} strokeWidth="1"/>
<rect x="410" y="40" width="10" height="10" rx="1" fill={C.gn} opacity=".6"/><text x="425" y="49" fontSize="8" fill={C.md} fontFamily={F.n}>Productivity growth (deflationary)</text>
<rect x="410" y="56" width="10" height="10" rx="1" fill={C.rd} opacity=".3"/><text x="425" y="65" fontSize="8" fill={C.md} fontFamily={F.n}>Net inflation above productivity</text>
<text x="300" y="178" textAnchor="middle" fontSize="9" fill={C.ac} fontFamily={F.n} fontWeight="600">Real growth is inherently deflationary. The 2% target offsets this to keep tokens flowing.</text>
</svg>);

const G19=()=>(
<svg viewBox="0 0 600 170" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Wright's Law Flywheel: Flow → Production → Efficiency → More Flow</text>
{[{l:"Network flow ↑",x:150,y:50},{l:"Production volume ↑",x:450,y:50},{l:"Unit cost ↓",x:450,y:120},{l:"Demand & flow ↑",x:150,y:120}].map((s,i)=>(
<g key={i}><rect x={s.x-70} y={s.y-16} width="140" height="32" rx="4" fill={C.card} stroke={C.tl} strokeWidth="1.2"/>
<text x={s.x} y={s.y+4} textAnchor="middle" fontSize="10" fill={C.dk} fontFamily={F.n} fontWeight="600">{s.l}</text></g>))}
<line x1="225" y1="50" x2="372" y2="50" stroke={C.tl} strokeWidth="1" markerEnd="url(#a7)"/>
<line x1="450" y1="70" x2="450" y2="100" stroke={C.tl} strokeWidth="1" markerEnd="url(#a7)"/>
<line x1="375" y1="120" x2="225" y2="120" stroke={C.tl} strokeWidth="1" markerEnd="url(#a7)"/>
<line x1="150" y1="100" x2="150" y2="70" stroke={C.tl} strokeWidth="1" markerEnd="url(#a7)"/>
<defs><marker id="a7" markerWidth="6" markerHeight="4" refX="6" refY="2" orient="auto"><path d="M0,0 L6,2 L0,4" fill={C.tl}/></marker></defs>
<text x="300" y="85" textAnchor="middle" fontSize="18" fill={C.tl}>↻</text>
<text x="300" y="160" textAnchor="middle" fontSize="9" fill={C.tl} fontFamily={F.n} fontWeight="600">Deflationary virtuous cycle — the engine of real growth</text>
</svg>);

// ─── E. RISK EXPERT (20-24) ────────────────────────────────
const G20=()=>(
<svg viewBox="0 0 600 200" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Credit Crisis Cascade</text>
{[{l:"Expectations fail",d:"Future flow < credit claims",y:35,c:C.am},
{l:"Collateral deflates",d:"Asset prices fall → margin calls",y:70,c:C.or},
{l:"Credit contracts",d:"Lenders withdraw → deleveraging",y:105,c:C.rd},
{l:"Network flow collapses",d:"Velocity crashes → recession",y:140,c:C.rd},
{l:"Protocol stress",d:"Currency confidence tested",y:175,c:C.dk}].map((s,i)=>(
<g key={i}><rect x="60" y={s.y} width="220" height="28" rx="3" fill={C.card} stroke={s.c} strokeWidth="1.5"/>
<text x="70" y={s.y+17} fontSize="10" fill={s.c} fontFamily={F.s} fontWeight="700">{i+1}. {s.l}</text>
<rect x="300" y={s.y} width="240" height="28" rx="3" fill={C.pl}/>
<text x="420" y={s.y+18} textAnchor="middle" fontSize="9" fill={C.md} fontFamily={F.n}>{s.d}</text>
{i<4&&<line x1="170" y1={s.y+28} x2="170" y2={s.y+35} stroke={C.rd} strokeWidth="1" markerEnd="url(#a8)"/>}</g>))}
<defs><marker id="a8" markerWidth="5" markerHeight="4" refX="5" refY="2" orient="auto"><path d="M0,0 L5,2 L0,4" fill={C.rd}/></marker></defs>
</svg>);

const G21=()=>(
<svg viewBox="0 0 600 170" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Velocity Collapse During Credit Crisis</text>
<line x1="80" y1="140" x2="520" y2="140" stroke={C.lt} strokeWidth="1"/>
<line x1="80" y1="30" x2="80" y2="140" stroke={C.lt} strokeWidth="1"/>
<path d={`M80,70 L150,68 L220,66 L280,65 L300,64 L320,80 L340,105 L360,120 L400,128 L440,130 L520,131`} fill="none" stroke={C.rd} strokeWidth="2.5"/>
<line x1="300" y1="30" x2="300" y2="140" stroke={C.rd} strokeWidth=".5" strokeDasharray="3,3"/>
<text x="300" y="152" textAnchor="middle" fontSize="9" fill={C.rd} fontFamily={F.n} fontWeight="600">Crisis</text>
<text x="180" y="55" fontSize="9" fill={C.gn} fontFamily={F.n}>Pre-crisis: normal velocity</text>
<text x="440" y="120" fontSize="9" fill={C.rd} fontFamily={F.n}>Post: velocity collapses</text>
<text x="300" y="168" textAnchor="middle" fontSize="8" fill={C.mu} fontFamily={F.n} fontStyle="italic">M2 velocity fell from 1.7 to 1.1 after 2008 — a 35% collapse in network flow efficiency</text>
</svg>);

const G22=()=>(
<svg viewBox="0 0 600 180" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Network Topology Damage: Before and After Crisis</text>
{/* Before */}
{[{x:100,y:70},{x:140,y:100},{x:160,y:60},{x:120,y:130},{x:180,y:110},{x:80,y:100}].map(({x,y},i)=>(
<g key={`b${i}`}><circle cx={x} cy={y} r="8" fill={C.pl} stroke={C.gn} strokeWidth="1.2"/>
{i<5&&<line x1={x} y1={y} x2={[100,140,160,120,180,80][(i+1)%6]} y2={[70,100,60,130,110,100][(i+1)%6]} stroke={C.gn} strokeWidth=".8" opacity=".4"/>}</g>))}
<text x="130" y="155" textAnchor="middle" fontSize="9" fill={C.gn} fontFamily={F.n}>Before: dense, connected</text>
{/* After */}
{[{x:380,y:70,ok:true},{x:420,y:100,ok:true},{x:440,y:60,ok:false},{x:400,y:130,ok:true},{x:460,y:110,ok:false},{x:360,y:100,ok:false}].map(({x,y,ok},i)=>(
<g key={`a${i}`}><circle cx={x} cy={y} r="8" fill={ok?C.pl:"#FEE"} stroke={ok?C.ac:C.rd} strokeWidth="1.2" strokeDasharray={ok?"":"3,2"}/>
{ok&&i<3&&<line x1={x} y1={y} x2={[380,420,440][(i+1)%3]} y2={[70,100,60][(i+1)%3]} stroke={C.ac} strokeWidth=".8" opacity=".4"/>}</g>))}
<text x="420" y="155" textAnchor="middle" fontSize="9" fill={C.rd} fontFamily={F.n}>After: broken edges, isolated nodes</text>
<text x="300" y="175" textAnchor="middle" fontSize="9" fill={C.rd} fontFamily={F.n} fontWeight="600">Credit crisis removes temporal edges and isolates previously connected nodes</text>
</svg>);

const G23=()=>(
<svg viewBox="0 0 600 180" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">The Feedback Doom Loop</text>
{[{l:"Asset prices fall",x:120,y:50},{l:"Collateral shrinks",x:380,y:50},{l:"Credit tightens",x:380,y:130},{l:"Spending falls",x:120,y:130}].map((s,i)=>(
<g key={i}><rect x={s.x-65} y={s.y-16} width="130" height="32" rx="4" fill={C.card} stroke={C.rd} strokeWidth="1.2"/>
<text x={s.x} y={s.y+4} textAnchor="middle" fontSize="10" fill={C.rd} fontFamily={F.n} fontWeight="600">{s.l}</text></g>))}
<line x1="190" y1="50" x2="308" y2="50" stroke={C.rd} strokeWidth="1" markerEnd="url(#a9)"/>
<line x1="380" y1="70" x2="380" y2="108" stroke={C.rd} strokeWidth="1" markerEnd="url(#a9)"/>
<line x1="310" y1="130" x2="192" y2="130" stroke={C.rd} strokeWidth="1" markerEnd="url(#a9)"/>
<line x1="120" y1="108" x2="120" y2="70" stroke={C.rd} strokeWidth="1" markerEnd="url(#a9)"/>
<defs><marker id="a9" markerWidth="6" markerHeight="4" refX="6" refY="2" orient="auto"><path d="M0,0 L6,2 L0,4" fill={C.rd}/></marker></defs>
<text x="250" y="95" textAnchor="middle" fontSize="16" fill={C.rd}>↻</text>
<text x="250" y="108" textAnchor="middle" fontSize="8" fill={C.rd} fontFamily={F.n} fontWeight="600">Negative flywheel</text>
<text x="300" y="172" textAnchor="middle" fontSize="9" fill={C.rd} fontFamily={F.n} fontWeight="600">The reverse of the currency flywheel. Each step worsens the next.</text>
</svg>);

const G24=()=>(
<svg viewBox="0 0 600 170" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Historical Credit Crises: Recovery Duration</text>
{[{l:"1929 US",yrs:10,c:C.dk},{l:"1990 Japan",yrs:20,c:C.ac},{l:"2008 GFC",yrs:6,c:C.rd},{l:"1997 Asia",yrs:4,c:C.am},{l:"2020 COVID",yrs:1.5,c:C.gn}].map((d,i)=>{
const y=38+i*26;const w=d.yrs/20*350;
return(<g key={i}><text x="98" y={y+15} textAnchor="end" fontSize="9" fill={C.dk} fontFamily={F.n} fontWeight="500">{d.l}</text>
<rect x="105" y={y} width={w} height="20" rx="2" fill={d.c} opacity=".5"/>
<text x={110+w} y={y+14} fontSize="9" fill={d.c} fontFamily={F.n} fontWeight="600">{d.yrs}yr</text></g>);
})}
<text x="300" y="168" textAnchor="middle" fontSize="9" fill={C.mu} fontFamily={F.n} fontStyle="italic">Resolution method determines recovery speed. Japan's austerity → 20yr stagnation. GFC debasement → 6yr recovery.</text>
</svg>);

// ─── F. RESOLUTION EXPERT (25-29) ──────────────────────────
const G25=()=>(
<svg viewBox="0 0 600 220" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Four Paths Out of a Credit Crisis</text>
{[{n:1,l:"Austerity",d:"Choke network flow. Cut spending. Accept deflation.",eff:"Slow. Painful. Deepens crisis short-term.",c:C.dk,y:35},
{n:2,l:"Restructuring",d:"Extend & pretend. Renegotiate terms. Defer losses.",eff:"Delays reckoning. Distorts future credit signals.",c:C.am,y:80},
{n:3,l:"Redistribution",d:"Tax productive nodes to cover failed credit claims.",eff:"Politically charged. Punishes savers for borrower errors.",c:C.pu,y:125},
{n:4,l:"Debasement",d:"Dilute entire protocol. Print money. Inflate away debt.",eff:"Fastest recovery. Socialises losses across all holders.",c:C.ac,y:170}].map((s,i)=>(
<g key={i}><circle cx="40" cy={s.y+12} r="12" fill={s.c} opacity=".15"/><text x="40" y={s.y+16} textAnchor="middle" fontSize="11" fill={s.c} fontFamily={F.s} fontWeight="700">{s.n}</text>
<text x="65" y={s.y+8} fontSize="11" fill={s.c} fontFamily={F.s} fontWeight="700">{s.l}</text>
<text x="65" y={s.y+22} fontSize="8" fill={C.md} fontFamily={F.n}>{s.d}</text>
<text x="380" y={s.y+15} fontSize="8" fill={C.mu} fontFamily={F.n} fontStyle="italic">{s.eff}</text></g>))}
<text x="300" y="213" textAnchor="middle" fontSize="9" fill={C.ac} fontFamily={F.n} fontWeight="600">Most crises use a blend. The 2008 GFC used all four. Debasement was dominant.</text>
</svg>);

const G26=()=>(
<svg viewBox="0 0 600 160" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Resolution 1: Austerity — Choke the Network</text>
<rect x="50" y="35" width="500" height="35" rx="4" fill={C.pl} stroke={C.lt}/>
<text x="300" y="57" textAnchor="middle" fontSize="10" fill={C.dk} fontFamily={F.n}>Cut government spending → reduce credit → deflate asset prices → wait for organic recovery</text>
{/* Flow bar shrinking */}
{[100,85,70,55,45,40,38].map((w,i)=><rect key={i} x={70+i*72} y="85" width={w*.5} height="14" rx="2" fill={C.dk} opacity={.3+i*.08}/>)}
<text x="50" y="96" fontSize="8" fill={C.dk} fontFamily={F.n}>Flow:</text>
<text x="300" y="122" textAnchor="middle" fontSize="9" fill={C.rd} fontFamily={F.n} fontWeight="600">Network flow progressively shrinks. Example: Greece 2010-2018, GDP fell 25%.</text>
<text x="300" y="142" textAnchor="middle" fontSize="8" fill={C.mu} fontFamily={F.n} fontStyle="italic">Works eventually but at enormous human cost. The slowest resolution.</text>
</svg>);

const G27=()=>(
<svg viewBox="0 0 600 140" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Resolution 2: Restructuring — Extend & Pretend</text>
<rect x="50" y="35" width="500" height="35" rx="4" fill="#FEF5E7" stroke={C.am}/>
<text x="300" y="57" textAnchor="middle" fontSize="10" fill={C.am} fontFamily={F.n}>Renegotiate loans → extend maturities → reduce rates → pretend assets hold value</text>
<text x="300" y="92" textAnchor="middle" fontSize="9" fill={C.am} fontFamily={F.n} fontWeight="600">Delays recognition of loss. Future credit signals are distorted by fictional valuations.</text>
<text x="300" y="115" textAnchor="middle" fontSize="9" fill={C.mu} fontFamily={F.n} fontStyle="italic">Japan 1990-2010: "zombie banks" with unrealised losses on books for 20 years.</text>
<text x="300" y="132" textAnchor="middle" fontSize="8" fill={C.rd} fontFamily={F.n}>Risk: network forward expectations permanently impaired ("Japanification")</text>
</svg>);

const G28=()=>(
<svg viewBox="0 0 600 140" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Resolution 3: Redistribution — Tax & Transfer</text>
<rect x="50" y="35" width="500" height="35" rx="4" fill="#F3E8FF" stroke={C.pu}/>
<text x="300" y="57" textAnchor="middle" fontSize="10" fill={C.pu} fontFamily={F.n}>Take currency from productive nodes → use it to cover failed credit claims</text>
<text x="300" y="92" textAnchor="middle" fontSize="9" fill={C.pu} fontFamily={F.n} fontWeight="600">Punishes savers and taxpayers for borrower/lender errors. Creates moral hazard.</text>
<text x="300" y="115" textAnchor="middle" fontSize="9" fill={C.mu} fontFamily={F.n} fontStyle="italic">Example: bank bailouts funded by general taxation (TARP 2008, EU bank rescues).</text>
<text x="300" y="132" textAnchor="middle" fontSize="8" fill={C.rd} fontFamily={F.n}>Risk: political backlash, reduced trust in protocol fairness</text>
</svg>);

const G29=()=>(
<svg viewBox="0 0 600 160" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Resolution 4: Debasement — Dilute the Protocol</text>
<rect x="50" y="35" width="500" height="35" rx="4" fill="#E3F2FD" stroke={C.ac}/>
<text x="300" y="57" textAnchor="middle" fontSize="10" fill={C.ac} fontFamily={F.n}>Central bank creates new currency → inflates away real value of debt → all holders share the loss</text>
{/* Expanding bar */}
{[40,50,62,76,92,110].map((w,i)=><rect key={i} x={70+i*80} y="85" width={w*.5} height="14" rx="2" fill={C.ac} opacity={.5-i*.04}/>)}
<text x="50" y="96" fontSize="8" fill={C.ac} fontFamily={F.n}>M0:</text>
<text x="300" y="122" textAnchor="middle" fontSize="9" fill={C.ac} fontFamily={F.n} fontWeight="600">Every holder's purchasing power diluted equally. Debt shrinks in real terms.</text>
<text x="300" y="142" textAnchor="middle" fontSize="8" fill={C.gn} fontFamily={F.n}>2008-2020 QE: Fed balance sheet $800B → $9T. Fastest recovery of the four paths.</text>
<text x="300" y="158" textAnchor="middle" fontSize="8" fill={C.rd} fontFamily={F.n}>Risk: if overdone → wasting state. Must stay within Goldilocks Rate tolerance.</text>
</svg>);

// ─── G. SYNTHESIS EXPERT (30) ──────────────────────────────
const G30=()=>(
<svg viewBox="0 0 600 280" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Complete Credit Lifecycle in the Currency Network</text>
{[{l:"1. Protocol stabilises",d:"Low inflation, trusted nodes",y:35,c:C.ac},
{l:"2. Credit emerges",d:"Forward claims on network utility",y:65,c:C.gn},
{l:"3. Good credit → flow accelerates",d:"Productive capex, Wright's Law",y:95,c:C.gn},
{l:"4. Optimism → credit expands",d:"Asset prices rise, collateral grows",y:125,c:C.tl},
{l:"5. Expectations overshoot",d:"Claims > future deliverable flow",y:155,c:C.am},
{l:"6. Minsky moment",d:"Ponzi share collapses, cascade begins",y:185,c:C.rd},
{l:"7. Resolution (4 paths)",d:"Austerity / Restructure / Redistribute / Debase",y:215,c:C.ac},
{l:"8. Recovery → cycle restarts",d:"Protocol survives if Goldilocks holds",y:245,c:C.gn}].map((s,i)=>(
<g key={i}><rect x="60" y={s.y} width="480" height="24" rx="3" fill={C.card} stroke={s.c} strokeWidth="1.2"/>
<text x="75" y={s.y+16} fontSize="10" fill={s.c} fontFamily={F.s} fontWeight="700">{s.l}</text>
<text x="530" y={s.y+16} textAnchor="end" fontSize="8" fill={C.md} fontFamily={F.n}>{s.d}</text>
{i<7&&<line x1="300" y1={s.y+24} x2="300" y2={s.y+30} stroke={C.lt} strokeWidth="1"/>}</g>))}
</svg>);

// ═══ ALL GRAPHICS DATA ════════════════════════════════════
const ALL=[
{num:1,title:"Currency → Credit Evolution",cat:"A",ch:"New §X.1",Comp:G1,bluf:"Currency evolves from commodity (high redemption) to fiat (zero redemption) to credit (forward claim). Credit emerges when network belief in future flow is strong enough."},
{num:2,title:"Future Flow Brought Forward",cat:"A",ch:"New §X.1",Comp:G2,bluf:"Credit pulls future network utility into the present. A factory financed today vs saved for 20 years creates 19 extra years of network flow."},
{num:3,title:"Redemption Utility Decay",cat:"A",ch:"New §X.1",Comp:G3,bluf:"As a protocol matures, redemption utility falls to zero. Network information becomes 100% of value. P = MAX[R, N+S]."},
{num:4,title:"Credit Multiplier Effect",cat:"A",ch:"New §X.2",Comp:G4,bluf:"Credit multiplies M0 by ~9× in the US, enabling flow rates that physical currency alone cannot support."},
{num:5,title:"Credit Emergence Conditions",cat:"A",ch:"New §X.2",Comp:G5,bluf:"Credit requires four conditions: stable protocol, network maturity, expectations alignment, and legal enforcement. Remove one → credit fails."},
{num:6,title:"Cash vs Credit Network Topology",cat:"B",ch:"New §X.2",Comp:G6,bluf:"Credit adds temporal edges to the network graph, connecting present nodes to future states. More edges = more possible transactions."},
{num:7,title:"Factory Example: Save vs Finance",cat:"B",ch:"New §X.2",Comp:G7,bluf:"Financing creates 19 years of additional network flow versus saving. Credit accelerates capital formation by a generation."},
{num:8,title:"Credit/GDP Ratio Over Time",cat:"B",ch:"New §X.3",Comp:G8,bluf:"Private credit/GDP has risen from ~50% in 1950 to ~160% today. Credit claims now exceed annual output by 60%."},
{num:9,title:"Network Flow Velocity Boost",cat:"B",ch:"New §X.3",Comp:G9,bluf:"Credit-enhanced networks transact 5-10× more volume than base money alone. Flow velocity is a function of credit depth."},
{num:10,title:"Good Credit vs Bad Credit",cat:"B",ch:"New §X.3",Comp:G10,bluf:"Productive credit creates future flow to repay itself. Speculative credit just redistributes existing claims without generating new flow."},
{num:11,title:"The Credit Cycle",cat:"C",ch:"New §X.4",Comp:G11,bluf:"Recovery → expansion → euphoria → crisis → resolution. The cycle is endogenous to network dynamics, not an external shock."},
{num:12,title:"Credit as S/D Shifter",cat:"C",ch:"New §X.4",Comp:G12,bluf:"Credit dynamically expands effective currency supply, shifting the supply curve right and lowering the equilibrium interest rate."},
{num:13,title:"The Expectations Gap",cat:"C",ch:"New §X.4",Comp:G13,bluf:"When credit claims exceed deliverable future flow, the gap becomes a crisis trigger. The wider the gap, the harder the collapse."},
{num:14,title:"Minsky: Hedge → Speculative → Ponzi",cat:"C",ch:"New §X.4",Comp:G14,bluf:"During expansion, credit quality drifts from hedge to speculative to Ponzi. The system becomes fragile without anyone noticing."},
{num:15,title:"Credit Quality Spectrum",cat:"C",ch:"New §X.4",Comp:G15,bluf:"From secured productive (factory mortgage) to unsecured speculative (crypto leverage). The spectrum predicts crisis severity."},
{num:16,title:"Wright's Law",cat:"D",ch:"New §X.5",Comp:G16,bluf:"Each doubling of cumulative production reduces cost by ~20%. Solar, batteries, semiconductors all follow this curve."},
{num:17,title:"Innovation: Non-Limiting Factor",cat:"D",ch:"New §X.5",Comp:G17,bluf:"Resources are finite. Innovation is not. Wright's Law makes productivity growth inherently unbounded — a deflationary force."},
{num:18,title:"Productivity-Inflation Offset",cat:"D",ch:"New §X.5",Comp:G18,bluf:"Real productivity growth is deflationary. The 2% inflation target offsets this natural deflation to keep tokens in currency state."},
{num:19,title:"Wright's Law Flywheel",cat:"D",ch:"New §X.5",Comp:G19,bluf:"Flow → production → efficiency → lower cost → more demand → more flow. A virtuous deflationary cycle that is the true engine of growth."},
{num:20,title:"Credit Crisis Cascade",cat:"E",ch:"New §X.6",Comp:G20,bluf:"Five-step waterfall: expectations fail → collateral deflates → credit contracts → flow collapses → protocol stress."},
{num:21,title:"Velocity Collapse",cat:"E",ch:"New §X.6",Comp:G21,bluf:"M2 velocity fell 35% after 2008. Credit crises don't just destroy credit — they destroy the base currency's flow efficiency."},
{num:22,title:"Network Topology Damage",cat:"E",ch:"New §X.6",Comp:G22,bluf:"Credit crisis removes temporal edges and isolates previously connected nodes. The network graph becomes sparse and fragmented."},
{num:23,title:"Feedback Doom Loop",cat:"E",ch:"New §X.6",Comp:G23,bluf:"The reverse of the currency flywheel. Asset falls → collateral shrinks → credit tightens → spending falls → assets fall further."},
{num:24,title:"Historical Crisis Durations",cat:"E",ch:"New §X.6",Comp:G24,bluf:"Recovery ranges from 1.5 years (COVID, fast debasement) to 20 years (Japan, austerity). Resolution method determines timeline."},
{num:25,title:"Four Resolution Paths",cat:"F",ch:"New §X.7",Comp:G25,bluf:"Austerity, restructuring, redistribution, debasement. Most crises use a blend. The 2008 GFC used all four with debasement dominant."},
{num:26,title:"Austerity: Choke Flow",cat:"F",ch:"New §X.7",Comp:G26,bluf:"Cut spending → deflation → wait. Greece 2010-2018: GDP fell 25%. The slowest, most painful path."},
{num:27,title:"Restructuring: Extend & Pretend",cat:"F",ch:"New §X.7",Comp:G27,bluf:"Delay loss recognition. Japan 1990-2010: zombie banks carried fictional asset values for 20 years. Impairs forward expectations."},
{num:28,title:"Redistribution: Tax & Transfer",cat:"F",ch:"New §X.7",Comp:G28,bluf:"Taxpayers cover failed credit. TARP, EU bank rescues. Creates moral hazard and political backlash."},
{num:29,title:"Debasement: Dilute Protocol",cat:"F",ch:"New §X.7",Comp:G29,bluf:"Create new currency to inflate away debt. Fed: $800B → $9T. Fastest recovery. Risk: overshoot into wasting state."},
{num:30,title:"Complete Credit Lifecycle",cat:"G",ch:"New §X.8",Comp:G30,bluf:"Eight-step cycle from protocol stability through credit emergence, expansion, overshoot, crisis, resolution, and restart."},
];

const CATS=[
{id:"A",label:"Emergence",desc:"How credit is born",count:5,expert:"Emergence Expert"},
{id:"B",label:"Network Topology",desc:"What credit does to the graph",count:5,expert:"Network Topology Expert"},
{id:"C",label:"Flow Dynamics",desc:"Credit cycle & quality",count:5,expert:"Flow Dynamics Expert"},
{id:"D",label:"Wright's Law",desc:"Deflationary innovation",count:4,expert:"Innovation Expert"},
{id:"E",label:"Crisis Mechanics",desc:"When expectations fail",count:5,expert:"Risk Expert"},
{id:"F",label:"Four Resolutions",desc:"Paths out of crisis",count:5,expert:"Resolution Expert"},
{id:"G",label:"Synthesis",desc:"Complete lifecycle",count:1,expert:"Synthesis Expert"},
];

// ─── MAIN ─────────────────────────────────────────────
export default function CreditGraphics(){
const[cat,setCat]=useState("A");
const[open,setOpen]=useState(null);
const[showAll,setShowAll]=useState(false);
const items=showAll?ALL:ALL.filter(g=>g.cat===cat);

return(
<div style={{fontFamily:F.n,background:C.bg,minHeight:"100vh",padding:"28px 16px"}}>
<div style={{maxWidth:740,margin:"0 auto"}}>
<div style={{fontSize:10,letterSpacing:3,color:C.mu,fontWeight:600,textTransform:"uppercase"}}>The Goldilocks Rate · Credit & Innovation</div>
<div style={{fontSize:22,fontWeight:700,fontFamily:F.s,color:C.dk,marginTop:4,lineHeight:1.2}}>30 Graphics: Credit as Emergent Network Property</div>
<div style={{fontSize:12,color:C.md,marginTop:6,lineHeight:1.6,maxWidth:620}}>
Credit emerges when currency networks stabilise. It pulls future flow forward, accelerates growth via Wright's Law, and periodically collapses when expectations overshoot reality. Eight MECE expert perspectives. Mapped to book chapters.
</div>

{/* 8 experts summary */}
<div style={{display:"grid",gridTemplateColumns:"repeat(4,1fr)",gap:6,marginTop:16}}>
{CATS.map(c=>(
<div key={c.id} style={{padding:"8px 10px",background:C.card,border:`1px solid ${C.lt}`,borderRadius:4}}>
<div style={{fontSize:10,fontWeight:700,color:C.ac,fontFamily:F.s}}>{c.id}. {c.label}</div>
<div style={{fontSize:8,color:C.mu}}>{c.expert} · {c.count} graphics</div>
</div>))}
</div>

<div style={{display:"flex",gap:8,marginTop:16,flexWrap:"wrap"}}>
<button onClick={()=>{setShowAll(false);setCat("A");setOpen(null);}} style={{padding:"6px 12px",fontSize:11,background:!showAll?C.ac:C.pl,color:!showAll?"#fff":C.md,border:"none",borderRadius:4,cursor:"pointer",fontWeight:600}}>By Category</button>
<button onClick={()=>{setShowAll(true);setOpen(null);}} style={{padding:"6px 12px",fontSize:11,background:showAll?C.ac:C.pl,color:showAll?"#fff":C.md,border:"none",borderRadius:4,cursor:"pointer",fontWeight:600}}>All 30</button>
</div>

{!showAll&&(
<div style={{display:"flex",gap:0,marginTop:12,borderBottom:`1px solid ${C.lt}`,overflowX:"auto"}}>
{CATS.map(c=>(
<button key={c.id} onClick={()=>{setCat(c.id);setOpen(null);}} style={{padding:"8px 10px",fontSize:11,cursor:"pointer",background:"none",border:"none",borderBottom:cat===c.id?`2px solid ${C.ac}`:"2px solid transparent",color:cat===c.id?C.dk:C.md,fontWeight:cat===c.id?600:400,whiteSpace:"nowrap",marginBottom:-1}}>{c.id}. {c.label} <span style={{fontSize:9,color:C.mu}}>({c.count})</span></button>
))}
</div>)}

<div style={{marginTop:14,display:"flex",flexDirection:"column",gap:12}}>
{items.map(g=>{const isO=open===g.num;return(
<div key={g.num} onClick={()=>setOpen(isO?null:g.num)} style={{background:C.card,border:`1px solid ${isO?C.ac:C.lt}`,borderRadius:5,padding:18,cursor:"pointer",transition:"border-color .15s"}}>
<div style={{display:"flex",alignItems:"baseline",gap:8,marginBottom:4}}>
<span style={{fontSize:18,fontFamily:F.s,fontWeight:700,color:C.ac,lineHeight:1}}>{g.num}</span>
<span style={{fontSize:14,fontFamily:F.s,fontWeight:700,color:C.dk}}>{g.title}</span>
</div>
<div style={{display:"flex",gap:5,marginBottom:6,flexWrap:"wrap"}}><Tag>{g.ch}</Tag><Tag color={C.mu}>Cat {g.cat}</Tag></div>
<div style={{fontSize:12,color:C.dk,lineHeight:1.6}}>{g.bluf}</div>
{isO&&<div style={{marginTop:14,paddingTop:14,borderTop:`1px solid ${C.lt}`}}><g.Comp/></div>}
{!isO&&<div style={{marginTop:4,fontSize:10,color:C.mu}}>Click to expand</div>}
</div>);})}
</div>

<div style={{marginTop:28,paddingTop:14,borderTop:`1px solid ${C.lt}`,fontSize:10,color:C.mu,lineHeight:1.6}}>
Sources: Network Capital (SSRN 3281845) · BIS · Federal Reserve · Dalio (Bridgewater) · Wright (1936) · Minsky (1986)<br/>
30 MECE graphics: Emergence (5) · Topology (5) · Dynamics (5) · Wright's Law (4) · Crisis (5) · Resolution (5) · Synthesis (1)
</div>
</div></div>);
}
