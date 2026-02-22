import { useState } from "react";

const C = {
  bg:"#FAFAF8",card:"#FFFFFF",dk:"#141414",md:"#5C5C5C",lt:"#E4E4E0",
  ac:"#2B5A82",gn:"#2D6A4F",rd:"#B83A2A",am:"#A37B00",
  b2:"#4388B5",pl:"#F2F2EE",mu:"#8E8E88",vi:"#F7F7F5",
  tl:"#1A6B5C",or:"#C27022",pu:"#6B3FA0",pk:"#9B2C6B"
};
const F={s:"Georgia,serif",n:"'Helvetica Neue',Helvetica,Arial,sans-serif"};
const Tag=({children,color=C.ac})=><span style={{fontSize:9,fontFamily:F.n,fontWeight:600,color,background:`${color}11`,padding:"2px 6px",borderRadius:3,letterSpacing:.5}}>{children}</span>;

// ══════════════════════════════════════════════════════════════
// CATEGORY H: ORIGINS OF CREDIT (G31-G35)
// Trade settlement → receivables → invisible money
// ══════════════════════════════════════════════════════════════

const G31=()=>(
<svg viewBox="0 0 600 220" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">The First Credit: Trade Settlement & the Clearing Process</text>
{/* Trade → settlement gap → receivable → clearing */}
{[{x:75,y:50,l:"Trade occurs",d:"Goods change hands",c:C.ac},
{x:225,y:50,l:"Settlement gap",d:"Payment not yet received",c:C.am},
{x:375,y:50,l:"Receivable exists",d:"A claim on future payment",c:C.gn},
{x:525,y:50,l:"Settlement clears",d:"Payment received, credit extinguished",c:C.tl}].map((s,i)=>(
<g key={i}><rect x={s.x-65} y={s.y-15} width="130" height="50" rx="4" fill={C.card} stroke={s.c} strokeWidth="1.5"/>
<text x={s.x} y={s.y+3} textAnchor="middle" fontSize="10" fill={s.c} fontFamily={F.s} fontWeight="700">{s.l}</text>
<text x={s.x} y={s.y+20} textAnchor="middle" fontSize="8" fill={C.md} fontFamily={F.n}>{s.d}</text>
{i<3&&<line x1={s.x+68} y1={s.y+3} x2={s.x+82} y2={s.y+3} stroke={C.lt} strokeWidth="1" markerEnd="url(#h1)"/>}</g>))}
<defs><marker id="h1" markerWidth="6" markerHeight="4" refX="6" refY="2" orient="auto"><path d="M0,0 L6,2 L0,4" fill={C.lt}/></marker></defs>
{/* Timeline underneath */}
<rect x="75" y="110" width="450" height="30" rx="4" fill={C.pl} stroke={C.lt}/>
<text x="100" y="129" fontSize="9" fill={C.dk} fontFamily={F.n} fontWeight="600">Day 0: trade</text>
<text x="300" y="129" textAnchor="middle" fontSize="9" fill={C.am} fontFamily={F.n} fontWeight="600">Day 1-30: receivable outstanding</text>
<text x="500" y="129" textAnchor="end" fontSize="9" fill={C.tl} fontFamily={F.n} fontWeight="600">Day 30: cleared</text>
<rect x="140" y="118" width="310" height="4" rx="2" fill={C.am} opacity=".3"/>
<text x="300" y="160" textAnchor="middle" fontSize="9" fill={C.dk} fontFamily={F.n} fontWeight="600">This settlement gap is the first credit. It is invisible. It is everywhere.</text>
<text x="300" y="178" textAnchor="middle" fontSize="8" fill={C.mu} fontFamily={F.n} fontStyle="italic">Every merchant who ships before payment has extended credit. Every invoice outstanding is a loan.</text>
<text x="300" y="196" textAnchor="middle" fontSize="8" fill={C.ac} fontFamily={F.n}>US trade receivables outstanding: ~$4.5 trillion (Federal Reserve Flow of Funds)</text>
</svg>);

const G32=()=>(
<svg viewBox="0 0 600 200" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">The Credit Ladder: From Settlement to Derivatives</text>
{[{l:"Trade receivables",d:"30-day invoices. Invisible. ~$4.5T",y:38,w:80,c:C.tl},
{l:"Trade credit lines",d:"Revolving merchant-to-merchant. ~$3T",y:68,w:120,c:C.gn},
{l:"Bank loans",d:"Formal lending. Secured/unsecured. ~$12T",y:98,w:200,c:C.ac},
{l:"Bonds & securities",d:"Tradeable credit. Corporate + sovereign. ~$50T",y:128,w:320,c:C.b2},
{l:"Derivatives",d:"Claims on claims. Notional ~$600T",y:158,w:480,c:C.pu}].map((s,i)=>(
<g key={i}><rect x={300-s.w/2} y={s.y} width={s.w} height="24" rx="3" fill={s.c} opacity=".12" stroke={s.c} strokeWidth="1"/>
<text x="300" y={s.y+16} textAnchor="middle" fontSize="9" fill={s.c} fontFamily={F.n} fontWeight="600">{s.l}</text>
<text x={300+s.w/2+8} y={s.y+16} fontSize="8" fill={C.md} fontFamily={F.n}>{s.d}</text></g>))}
<text x="300" y="195" textAnchor="middle" fontSize="9" fill={C.rd} fontFamily={F.n} fontWeight="600">Each rung is more visible, more formal, more leveraged — and further from real flow</text>
</svg>);

const G33=()=>(
<svg viewBox="0 0 600 180" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Invisible Money: The Receivables Iceberg</text>
{/* Iceberg */}
<line x1="100" y1="90" x2="500" y2="90" stroke={C.ac} strokeWidth="1.5" strokeDasharray="6,3"/>
<text x="520" y="93" fontSize="8" fill={C.ac} fontFamily={F.n} fontWeight="600">Visibility line</text>
{/* Above waterline */}
<path d="M220,90 L300,30 L380,90 Z" fill={C.ac} opacity=".15" stroke={C.ac} strokeWidth="1"/>
<text x="300" y="65" textAnchor="middle" fontSize="9" fill={C.ac} fontFamily={F.n} fontWeight="600">M0 + Bank deposits</text>
<text x="300" y="78" textAnchor="middle" fontSize="8" fill={C.ac} fontFamily={F.n}>~$21T visible</text>
{/* Below waterline */}
<path d="M140,90 L300,170 L460,90 Z" fill={C.tl} opacity=".1" stroke={C.tl} strokeWidth="1"/>
<text x="300" y="115" textAnchor="middle" fontSize="10" fill={C.tl} fontFamily={F.s} fontWeight="700">Trade credit & receivables</text>
<text x="300" y="132" textAnchor="middle" fontSize="9" fill={C.tl} fontFamily={F.n}>~$4.5T US alone. Invisible. Unregulated.</text>
<text x="300" y="148" textAnchor="middle" fontSize="8" fill={C.md} fontFamily={F.n}>Every business with outstanding invoices is an unregulated bank.</text>
<text x="300" y="175" textAnchor="middle" fontSize="8" fill={C.mu} fontFamily={F.n} fontStyle="italic">Most "money" in the economy is not money at all — it is unsettled credit between merchants.</text>
</svg>);

const G34=()=>(
<svg viewBox="0 0 600 170" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">The Merchant Clearing House → Central Bank Evolution</text>
{[{x:100,l:"Merchant ledger",d:"1200s: Bilateral tallies",yr:"1200",c:C.am},
{x:220,l:"Bills of exchange",d:"1400s: Transferable IOUs",yr:"1400",c:C.or},
{x:340,l:"Clearing house",d:"1773: Reconcile net balances",yr:"1773",c:C.ac},
{x:460,l:"Central bank",d:"1913+: Lender of last resort",yr:"1913",c:C.gn}].map((s,i)=>(
<g key={i}><rect x={s.x-52} y="35" width="104" height="60" rx="4" fill={C.card} stroke={s.c} strokeWidth="1.2"/>
<text x={s.x} y="52" textAnchor="middle" fontSize="9" fill={s.c} fontFamily={F.s} fontWeight="700">{s.l}</text>
<text x={s.x} y="68" textAnchor="middle" fontSize="7.5" fill={C.md} fontFamily={F.n}>{s.d}</text>
<text x={s.x} y="85" textAnchor="middle" fontSize="8" fill={s.c} fontFamily={F.n} fontWeight="600">{s.yr}</text>
{i<3&&<line x1={s.x+55} y1="65" x2={s.x+63} y2="65" stroke={C.lt} strokeWidth="1" markerEnd="url(#h2)"/>}</g>))}
<defs><marker id="h2" markerWidth="5" markerHeight="4" refX="5" refY="2" orient="auto"><path d="M0,0 L5,2 L0,4" fill={C.lt}/></marker></defs>
<text x="300" y="120" textAnchor="middle" fontSize="9" fill={C.dk} fontFamily={F.n} fontWeight="600">Central banks evolved from private clearing functions — not the other way around.</text>
<text x="300" y="140" textAnchor="middle" fontSize="8" fill={C.mu} fontFamily={F.n} fontStyle="italic">The Bank of England (1694), Riksbank (1668), Federal Reserve (1913) — all began as clearing houses.</text>
<text x="300" y="158" textAnchor="middle" fontSize="8" fill={C.ac} fontFamily={F.n}>The institution that settles credit naturally becomes the institution that governs credit.</text>
</svg>);

const G35=()=>(
<svg viewBox="0 0 600 170" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Netting: How Clearing Compresses Credit</text>
{/* Before netting */}
<text x="150" y="38" textAnchor="middle" fontSize="10" fill={C.rd} fontFamily={F.s} fontWeight="700">Before netting</text>
{[{f:"A→B",v:"$100"},{f:"B→C",v:"$80"},{f:"C→A",v:"$60"}].map((s,i)=>(
<text key={i} x="150" y={58+i*18} textAnchor="middle" fontSize="9" fill={C.md} fontFamily={F.n}>{s.f}: {s.v}</text>))}
<text x="150" y="118" textAnchor="middle" fontSize="9" fill={C.rd} fontFamily={F.n} fontWeight="600">Gross: $240 outstanding</text>
{/* After netting */}
<text x="450" y="38" textAnchor="middle" fontSize="10" fill={C.gn} fontFamily={F.s} fontWeight="700">After netting</text>
{[{f:"A→B",v:"$40"},{f:"B→C",v:"$20"},{f:"C→A",v:"$0"}].map((s,i)=>(
<text key={i} x="450" y={58+i*18} textAnchor="middle" fontSize="9" fill={C.md} fontFamily={F.n}>{s.f}: {s.v}</text>))}
<text x="450" y="118" textAnchor="middle" fontSize="9" fill={C.gn} fontFamily={F.n} fontWeight="600">Net: $60 outstanding (75% reduced)</text>
<line x1="280" y1="55" x2="330" y2="55" stroke={C.lt} strokeWidth="1.5" markerEnd="url(#h3)"/>
<text x="305" y="48" textAnchor="middle" fontSize="8" fill={C.ac} fontFamily={F.n}>Clear</text>
<defs><marker id="h3" markerWidth="6" markerHeight="4" refX="6" refY="2" orient="auto"><path d="M0,0 L6,2 L0,4" fill={C.lt}/></marker></defs>
<text x="300" y="145" textAnchor="middle" fontSize="9" fill={C.dk} fontFamily={F.n} fontWeight="600">Clearing houses reduce systemic credit exposure by 70-90% through multilateral netting.</text>
<text x="300" y="163" textAnchor="middle" fontSize="8" fill={C.mu} fontFamily={F.n} fontStyle="italic">This is why clearing house failure is systemically catastrophic — it re-grosses all exposure instantly.</text>
</svg>);

// ══════════════════════════════════════════════════════════════
// CATEGORY I: THE TRIPARTITE POWER STRUCTURE (G36-G42)
// Bankers / Populace / Politicians — "Fragile by Design"
// ══════════════════════════════════════════════════════════════

const G36=()=>(
<svg viewBox="0 0 600 260" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">The Tripartite Power Structure of Credit</text>
{/* Triangle */}
<polygon points="300,45 120,200 480,200" fill="none" stroke={C.lt} strokeWidth="1.5"/>
{/* Vertices */}
{[{x:300,y:38,l:"Politicians",d:"Set rules. Control fiscal policy.",d2:"Power: legislation, taxation, regulation",c:C.pu},
{x:105,y:210,l:"Bankers",d:"Create credit. Price risk.",d2:"Power: credit allocation, interest rates",c:C.ac},
{x:495,y:210,l:"Populace",d:"Accept currency. Bear costs.",d2:"Power: votes, protests, capital flight",c:C.gn}].map((s,i)=>(
<g key={i}><circle cx={s.x} cy={s.y+10} r="20" fill={s.c} opacity=".12" stroke={s.c} strokeWidth="1.5"/>
<text x={s.x} y={s.y+14} textAnchor="middle" fontSize="10" fill={s.c} fontFamily={F.s} fontWeight="700">{s.l}</text>
<text x={s.x} y={s.y+32} textAnchor="middle" fontSize="8" fill={C.md} fontFamily={F.n}>{s.d}</text>
<text x={s.x} y={s.y+44} textAnchor="middle" fontSize="7.5" fill={s.c} fontFamily={F.n} fontStyle="italic">{s.d2}</text></g>))}
{/* Edge labels */}
<text x="190" y="120" textAnchor="middle" fontSize="8" fill={C.dk} fontFamily={F.n} transform="rotate(-36,190,120)">Regulation & charters</text>
<text x="410" y="120" textAnchor="middle" fontSize="8" fill={C.dk} fontFamily={F.n} transform="rotate(36,410,120)">Elections & legitimacy</text>
<text x="300" y="215" textAnchor="middle" fontSize="8" fill={C.dk} fontFamily={F.n}>Deposits & loan demand</text>
<text x="300" y="245" textAnchor="middle" fontSize="9" fill={C.rd} fontFamily={F.n} fontWeight="600">Which resolution path dominates depends on which vertex has the most power at the moment of crisis.</text>
<text x="300" y="258" textAnchor="middle" fontSize="8" fill={C.mu} fontFamily={F.n} fontStyle="italic">Calomiris & Haber, Fragile by Design (2014)</text>
</svg>);

const G37=()=>(
<svg viewBox="0 0 600 220" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Power Determines Resolution Path</text>
{/* Matrix */}
{(() => {
const rows = [
  {dom:"Bankers dominant",path:"Redistribution (bailout)",ex:"US 2008 (TARP)",who:"Taxpayers absorb losses",c:C.ac},
  {dom:"Politicians dominant",path:"Debasement (print)",ex:"Argentina, Weimar",who:"All holders via inflation",c:C.pu},
  {dom:"Populace dominant",path:"Restructuring / default",ex:"Iceland 2008",who:"Creditors take haircut",c:C.gn},
  {dom:"Balanced / strong institutions",path:"Blend of all four",ex:"US 2020 (COVID)",who:"Costs distributed broadly",c:C.tl},
];
return rows.map((r2,i)=>(
<g key={i}><rect x="40" y={38+i*42} width="520" height="36" rx="3" fill={C.card} stroke={r2.c} strokeWidth="1"/>
<text x="55" y={53+i*42} fontSize="9" fill={r2.c} fontFamily={F.s} fontWeight="700">{r2.dom}</text>
<text x="55" y={67+i*42} fontSize="8" fill={C.md} fontFamily={F.n}>{r2.path}</text>
<text x="340" y={53+i*42} fontSize="8" fill={C.dk} fontFamily={F.n} fontWeight="500">{r2.ex}</text>
<text x="340" y={67+i*42} fontSize="7.5" fill={C.mu} fontFamily={F.n} fontStyle="italic">{r2.who}</text></g>));
})()}
<text x="300" y="210" textAnchor="middle" fontSize="9" fill={C.rd} fontFamily={F.n} fontWeight="600">The "choice" of resolution is not economic. It is political. Power picks winners and losers.</text>
</svg>);

const G38=()=>(
<svg viewBox="0 0 600 200" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Historical Power Shifts: Who Pays?</text>
<line x1="80" y1="155" x2="520" y2="155" stroke={C.lt} strokeWidth="1"/>
{[{yr:"1929",l:"US Depression",dom:"Politicians (FDR)",path:"Restructure + regulate",y:50},
{yr:"1990",l:"Japan",dom:"Bankers",path:"Extend & pretend (20yr)",y:75},
{yr:"2008",l:"US GFC",dom:"Bankers (Goldman etc.)",path:"Bailout + debase",y:100},
{yr:"2008",l:"Iceland",dom:"Populace (referendum)",path:"Default on foreign debt",y:125},
{yr:"2015",l:"Greece",dom:"EU politicians",path:"Austerity imposed",y:150}].map((s,i)=>{
const x = 80 + i * 110;
return(<g key={i}><rect x={x-48} y="38" width="96" height="105" rx="3" fill={C.card} stroke={C.lt} strokeWidth="1"/>
<text x={x} y="52" textAnchor="middle" fontSize="9" fill={C.ac} fontFamily={F.s} fontWeight="700">{s.yr}</text>
<text x={x} y="66" textAnchor="middle" fontSize="8" fill={C.dk} fontFamily={F.n} fontWeight="600">{s.l}</text>
<text x={x} y="82" textAnchor="middle" fontSize="7.5" fill={C.pu} fontFamily={F.n}>{s.dom}</text>
<text x={x} y="100" textAnchor="middle" fontSize="7.5" fill={C.md} fontFamily={F.n}>{s.path}</text></g>);
})}
<text x="300" y="180" textAnchor="middle" fontSize="9" fill={C.dk} fontFamily={F.n} fontWeight="600">Same crisis type, different resolution — because the power balance differed.</text>
</svg>);

const G39=()=>(
<svg viewBox="0 0 600 210" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">The "Fragile by Design" Mechanism</text>
{/* Feedback loop: Politicians ↔ Bankers */}
<rect x="60" y="40" width="180" height="55" rx="5" fill={C.card} stroke={C.pu} strokeWidth="1.5"/>
<text x="150" y="60" textAnchor="middle" fontSize="10" fill={C.pu} fontFamily={F.s} fontWeight="700">Politicians</text>
<text x="150" y="78" textAnchor="middle" fontSize="8" fill={C.md} fontFamily={F.n}>Need funding, need growth</text>
<rect x="360" y="40" width="180" height="55" rx="5" fill={C.card} stroke={C.ac} strokeWidth="1.5"/>
<text x="450" y="60" textAnchor="middle" fontSize="10" fill={C.ac} fontFamily={F.s} fontWeight="700">Bankers</text>
<text x="450" y="78" textAnchor="middle" fontSize="8" fill={C.md} fontFamily={F.n}>Need charters, need deposits</text>
{/* Arrows between them */}
<path d="M245,55 L355,55" fill="none" stroke={C.dk} strokeWidth="1" markerEnd="url(#h4)"/>
<text x="300" y="50" textAnchor="middle" fontSize="7.5" fill={C.dk} fontFamily={F.n}>Charters + regulation + implicit guarantees</text>
<path d="M355,80 L245,80" fill="none" stroke={C.dk} strokeWidth="1" markerEnd="url(#h4)"/>
<text x="300" y="90" textAnchor="middle" fontSize="7.5" fill={C.dk} fontFamily={F.n}>Campaign funding + directed lending</text>
<defs><marker id="h4" markerWidth="5" markerHeight="4" refX="5" refY="2" orient="auto"><path d="M0,0 L5,2 L0,4" fill={C.dk}/></marker></defs>
{/* Populace below */}
<rect x="210" y="120" width="180" height="45" rx="5" fill={C.card} stroke={C.gn} strokeWidth="1.5"/>
<text x="300" y="140" textAnchor="middle" fontSize="10" fill={C.gn} fontFamily={F.s} fontWeight="700">Populace</text>
<text x="300" y="155" textAnchor="middle" fontSize="8" fill={C.md} fontFamily={F.n}>Bears the cost. Gets the vote.</text>
<text x="300" y="185" textAnchor="middle" fontSize="9" fill={C.rd} fontFamily={F.n} fontWeight="600">The deal: politicians grant bankers power to create credit. Bankers fund politicians.</text>
<text x="300" y="200" textAnchor="middle" fontSize="9" fill={C.rd} fontFamily={F.n} fontWeight="600">The populace pays when it fails — unless they have enough power to refuse.</text>
</svg>);

const G40=()=>(
<svg viewBox="0 0 600 200" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Institutional Strength Determines Crisis Severity</text>
{/* 2x2 matrix */}
<line x1="300" y1="45" x2="300" y2="175" stroke={C.lt} strokeWidth="1"/>
<line x1="80" y1="110" x2="520" y2="110" stroke={C.lt} strokeWidth="1"/>
<text x="190" y="42" textAnchor="middle" fontSize="9" fill={C.mu} fontFamily={F.n} fontWeight="600">Strong institutions</text>
<text x="410" y="42" textAnchor="middle" fontSize="9" fill={C.mu} fontFamily={F.n} fontWeight="600">Weak institutions</text>
<text x="68" y="80" textAnchor="middle" fontSize="8" fill={C.mu} fontFamily={F.n} transform="rotate(-90,68,80)">Balanced power</text>
<text x="68" y="145" textAnchor="middle" fontSize="8" fill={C.mu} fontFamily={F.n} transform="rotate(-90,68,145)">Concentrated power</text>
{/* Quadrants */}
<text x="190" y="72" textAnchor="middle" fontSize="10" fill={C.gn} fontFamily={F.s} fontWeight="700">Best case</text>
<text x="190" y="88" textAnchor="middle" fontSize="8" fill={C.md} fontFamily={F.n}>US 2020: fast blend resolution</text>
<text x="190" y="100" textAnchor="middle" fontSize="8" fill={C.gn} fontFamily={F.n}>Recovery: 1.5 years</text>
<text x="410" y="72" textAnchor="middle" fontSize="10" fill={C.am} fontFamily={F.s} fontWeight="700">Volatile</text>
<text x="410" y="88" textAnchor="middle" fontSize="8" fill={C.md} fontFamily={F.n}>Argentina: cycles of default</text>
<text x="410" y="100" textAnchor="middle" fontSize="8" fill={C.am} fontFamily={F.n}>Recovery: perpetual instability</text>
<text x="190" y="130" textAnchor="middle" fontSize="10" fill={C.am} fontFamily={F.s} fontWeight="700">Risky</text>
<text x="190" y="146" textAnchor="middle" fontSize="8" fill={C.md} fontFamily={F.n}>Japan 1990: banker-dominated</text>
<text x="190" y="158" textAnchor="middle" fontSize="8" fill={C.am} fontFamily={F.n}>Recovery: 20+ years</text>
<text x="410" y="130" textAnchor="middle" fontSize="10" fill={C.rd} fontFamily={F.s} fontWeight="700">Catastrophic</text>
<text x="410" y="146" textAnchor="middle" fontSize="8" fill={C.md} fontFamily={F.n}>Zimbabwe: political capture</text>
<text x="410" y="158" textAnchor="middle" fontSize="8" fill={C.rd} fontFamily={F.n}>Recovery: protocol death</text>
<text x="300" y="192" textAnchor="middle" fontSize="9" fill={C.ac} fontFamily={F.n} fontWeight="600">Strong institutions + balanced power = fastest, least painful crisis resolution.</text>
</svg>);

const G41=()=>(
<svg viewBox="0 0 600 200" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Power Balance Shift During a Crisis</text>
<line x1="80" y1="160" x2="520" y2="160" stroke={C.lt} strokeWidth="1"/>
<line x1="80" y1="30" x2="80" y2="160" stroke={C.lt} strokeWidth="1"/>
<text x="300" y="185" textAnchor="middle" fontSize="9" fill={C.mu} fontFamily={F.n}>Crisis timeline →</text>
<text x="40" y="95" textAnchor="middle" fontSize="9" fill={C.mu} fontFamily={F.n} transform="rotate(-90,40,95)">Relative power</text>
{/* Banker power drops, populace rises */}
<path d={`M90,50 Q200,48 280,65 Q350,80 420,100 Q480,115 510,120`} fill="none" stroke={C.ac} strokeWidth="2"/>
<text x="520" y="120" fontSize="8" fill={C.ac} fontFamily={F.n}>Bankers ↓</text>
<path d={`M90,120 Q200,118 280,105 Q350,85 420,65 Q480,50 510,45`} fill="none" stroke={C.gn} strokeWidth="2"/>
<text x="520" y="48" fontSize="8" fill={C.gn} fontFamily={F.n}>Populace ↑</text>
<path d={`M90,90 Q200,70 280,55 Q350,60 420,85 Q480,100 510,105`} fill="none" stroke={C.pu} strokeWidth="2" strokeDasharray="4,3"/>
<text x="520" y="105" fontSize="8" fill={C.pu} fontFamily={F.n}>Politicians ∿</text>
<line x1="280" y1="30" x2="280" y2="160" stroke={C.rd} strokeWidth=".5" strokeDasharray="3,3"/>
<text x="280" y="175" textAnchor="middle" fontSize="8" fill={C.rd} fontFamily={F.n}>Crisis peak</text>
<text x="140" y="145" fontSize="8" fill={C.mu} fontFamily={F.n}>Pre-crisis: bankers set terms</text>
<text x="430" y="145" fontSize="8" fill={C.mu} fontFamily={F.n}>Post-crisis: populace demands reform</text>
</svg>);

const G42=()=>(
<svg viewBox="0 0 600 170" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Central Bank Independence as Power Buffer</text>
{/* Triangle with CB in center */}
<polygon points="300,45 140,145 460,145" fill="none" stroke={C.lt} strokeWidth="1"/>
<text x="300" y="62" textAnchor="middle" fontSize="8" fill={C.pu} fontFamily={F.n}>Politicians</text>
<text x="128" y="155" textAnchor="middle" fontSize="8" fill={C.ac} fontFamily={F.n}>Bankers</text>
<text x="472" y="155" textAnchor="middle" fontSize="8" fill={C.gn} fontFamily={F.n}>Populace</text>
{/* CB in centre */}
<circle cx="300" cy="110" r="28" fill={C.tl} opacity=".12" stroke={C.tl} strokeWidth="1.5"/>
<text x="300" y="107" textAnchor="middle" fontSize="9" fill={C.tl} fontFamily={F.s} fontWeight="700">Central</text>
<text x="300" y="119" textAnchor="middle" fontSize="9" fill={C.tl} fontFamily={F.s} fontWeight="700">Bank</text>
<text x="300" y="165" textAnchor="middle" fontSize="9" fill={C.tl} fontFamily={F.n} fontWeight="600">An independent CB sits inside the triangle, buffering each vertex from the others.</text>
</svg>);

// ══════════════════════════════════════════════════════════════
// CATEGORY J: MACRO NARRATIVE INTEGRATION (G43-G45)
// ══════════════════════════════════════════════════════════════

const G43=()=>(
<svg viewBox="0 0 600 260" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Complete Credit Architecture: From Settlement to Crisis</text>
{[{l:"1. Trade settlement",d:"Receivables = first credit",y:35,c:C.tl},
{l:"2. Clearing emerges",d:"Merchants net balances",y:63,c:C.tl},
{l:"3. Banks formalise",d:"Clearing houses → banks → central bank",y:91,c:C.ac},
{l:"4. Credit multiplies",d:"M0 × ~9 = M2. Flow accelerates.",y:119,c:C.gn},
{l:"5. Power structure crystallises",d:"Bankers + Politicians + Populace",y:147,c:C.pu},
{l:"6. Credit cycle turns",d:"Minsky: hedge → speculative → Ponzi",y:175,c:C.am},
{l:"7. Crisis hits",d:"Expectations gap collapses",y:203,c:C.rd},
{l:"8. Tripartite resolves",d:"Power balance → resolution path → recovery",y:231,c:C.ac}].map((s,i)=>(
<g key={i}><rect x="60" y={s.y} width="480" height="22" rx="3" fill={C.card} stroke={s.c} strokeWidth="1"/>
<text x="75" y={s.y+15} fontSize="9" fill={s.c} fontFamily={F.s} fontWeight="700">{s.l}</text>
<text x="530" y={s.y+15} textAnchor="end" fontSize="8" fill={C.md} fontFamily={F.n}>{s.d}</text>
{i<7&&<line x1="300" y1={s.y+22} x2="300" y2={s.y+28} stroke={C.lt} strokeWidth=".8"/>}</g>))}
</svg>);

const G44=()=>(
<svg viewBox="0 0 600 180" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">Credit Within the Goldilocks Rate Framework</text>
{/* Main argument chain with credit overlay */}
{[{l:"Search function",ch:"Ch 2",c:C.ac},{l:"Three states",ch:"Ch 4",c:C.ac},{l:"Credit emerges",ch:"New",c:C.gn},{l:"Wright's Law",ch:"New",c:C.tl},{l:"Crisis cycle",ch:"New",c:C.rd},{l:"Tripartite resolves",ch:"New",c:C.pu},{l:"Goldilocks holds",ch:"Ch 12-14",c:C.ac}].map((s,i)=>(
<g key={i}><rect x={20+i*80} y="40" width="74" height="50" rx="3" fill={C.card} stroke={s.c} strokeWidth="1.2"/>
<text x={57+i*80} y="60" textAnchor="middle" fontSize="8" fill={s.c} fontFamily={F.s} fontWeight="700">{s.l}</text>
<text x={57+i*80} y="78" textAnchor="middle" fontSize="7" fill={C.mu} fontFamily={F.n}>{s.ch}</text>
{i<6&&<line x1={96+i*80} y1="65" x2={102+i*80} y2="65" stroke={C.lt} strokeWidth="1"/>}</g>))}
<rect x="180" y="105" width="240" height="40" rx="4" fill={C.pl} stroke={C.gn}/>
<text x="300" y="122" textAnchor="middle" fontSize="9" fill={C.gn} fontFamily={F.s} fontWeight="700">Credit is the temporal extension of the search function</text>
<text x="300" y="137" textAnchor="middle" fontSize="8" fill={C.md} fontFamily={F.n}>Currency resolves search in space. Credit resolves it in time.</text>
<text x="300" y="165" textAnchor="middle" fontSize="9" fill={C.ac} fontFamily={F.n} fontWeight="600">The Goldilocks Rate enables credit. Credit enables growth. Growth validates the rate.</text>
</svg>);

const G45=()=>(
<svg viewBox="0 0 600 200" style={{width:"100%"}}>
<text x="300" y="18" textAnchor="middle" fontSize="11" fill={C.dk} fontFamily={F.s} fontWeight="700">The Minto Pyramid: Credit Argument Structure</text>
{/* Top-level claim */}
<rect x="160" y="30" width="280" height="30" rx="4" fill={C.ac} opacity=".12" stroke={C.ac} strokeWidth="1.5"/>
<text x="300" y="50" textAnchor="middle" fontSize="10" fill={C.ac} fontFamily={F.s} fontWeight="700">Credit is an emergent property of stable currency networks</text>
{/* Three supporting pillars */}
{[{l:"Origins",d:"Settlement → receivables → clearing → banks",x:120,c:C.tl},
{l:"Dynamics",d:"Multiplier → cycle → Minsky → crisis",x:300,c:C.gn},
{l:"Governance",d:"Tripartite → resolution path → recovery",x:480,c:C.pu}].map((s,i)=>(
<g key={i}><line x1="300" y1="60" x2={s.x} y2="78" stroke={C.lt} strokeWidth="1"/>
<rect x={s.x-75} y="78" width="150" height="40" rx="3" fill={C.card} stroke={s.c} strokeWidth="1.2"/>
<text x={s.x} y="94" textAnchor="middle" fontSize="9" fill={s.c} fontFamily={F.s} fontWeight="700">{s.l}</text>
<text x={s.x} y="110" textAnchor="middle" fontSize="7.5" fill={C.md} fontFamily={F.n}>{s.d}</text></g>))}
{/* Bottom implication */}
<rect x="120" y="140" width="360" height="30" rx="4" fill={C.rd} opacity=".08" stroke={C.rd}/>
<text x="300" y="160" textAnchor="middle" fontSize="9" fill={C.rd} fontFamily={F.s} fontWeight="700">Implication: The Goldilocks Rate is the precondition for functioning credit markets</text>
<text x="300" y="190" textAnchor="middle" fontSize="8" fill={C.mu} fontFamily={F.n} fontStyle="italic">Without π ≈ g, credit cannot emerge. Without credit, temporal growth collapses. Without growth, the rate loses justification.</text>
</svg>);

// ═══ ALL 15 GRAPHICS DATA ════════════════════════════════
const ALL=[
{num:31,title:"The First Credit: Trade Settlement",cat:"H",ch:"New §A.0",Comp:G31,bluf:"Credit begins with the settlement gap. Every invoice outstanding is a loan. Every merchant who ships before payment has extended credit. This is invisible and everywhere — ~$4.5T in the US alone."},
{num:32,title:"The Credit Ladder",cat:"H",ch:"New §A.0",Comp:G32,bluf:"From trade receivables ($4.5T) through trade credit ($3T) to bank loans ($12T) to bonds ($50T) to derivatives ($600T notional). Each rung is more visible, more formal, and further from real flow."},
{num:33,title:"Invisible Money: The Receivables Iceberg",cat:"H",ch:"New §A.0",Comp:G33,bluf:"Most 'money' in the economy is not money. It is unsettled credit. The visible money supply (M0 + deposits, ~$21T) sits above the waterline. Below it: trillions in trade credit."},
{num:34,title:"Merchant Clearing House → Central Bank",cat:"H",ch:"New §A.0",Comp:G34,bluf:"Central banks evolved FROM private clearing functions, not the reverse. Bank of England, Riksbank, Federal Reserve — all began as settlement mechanisms. The institution that clears credit becomes the institution that governs it."},
{num:35,title:"Netting: How Clearing Compresses Credit",cat:"H",ch:"New §A.0",Comp:G35,bluf:"Multilateral netting reduces gross credit exposure by 70-90%. Three merchants owing each other $240 gross may owe only $60 net. Clearing house failure re-grosses all exposure instantly — hence systemic risk."},
{num:36,title:"The Tripartite Power Structure",cat:"I",ch:"New §B.5",Comp:G36,bluf:"Credit is governed by three social entities: bankers (create credit), politicians (set rules), populace (bear costs). Which vertex dominates determines which crisis resolution path is chosen."},
{num:37,title:"Power Determines Resolution Path",cat:"I",ch:"New §B.5",Comp:G37,bluf:"Banker-dominant → bailout (US 2008). Politician-dominant → print money (Argentina). Populace-dominant → default (Iceland 2008). Balanced → blend (US 2020). The 'choice' is political, not economic."},
{num:38,title:"Historical Power Shifts",cat:"I",ch:"New §B.5",Comp:G38,bluf:"Same crisis type, radically different resolution. US Depression vs Japan 1990 vs Iceland 2008 vs Greece 2015 — all credit crises, all resolved differently because the tripartite balance differed."},
{num:39,title:"Fragile by Design Mechanism",cat:"I",ch:"New §B.5",Comp:G39,bluf:"Politicians grant bankers the power to create credit. Bankers fund politicians. The populace pays when it fails. This is the core Calomiris-Haber thesis: banking fragility is not accidental but designed."},
{num:40,title:"Institutional Strength Matrix",cat:"I",ch:"New §B.5",Comp:G40,bluf:"Strong institutions + balanced power = fast recovery (US 2020, 1.5yr). Weak institutions + concentrated power = catastrophe (Zimbabwe, protocol death). The 2×2 matrix predicts crisis outcomes."},
{num:41,title:"Power Balance Shift During Crisis",cat:"I",ch:"New §B.5",Comp:G41,bluf:"Pre-crisis: bankers dominate, set terms. During crisis: politicians seize initiative. Post-crisis: populace demands reform. The power cycle tracks the credit cycle with a lag."},
{num:42,title:"Central Bank as Power Buffer",cat:"I",ch:"New §B.5",Comp:G42,bluf:"An independent central bank sits inside the tripartite triangle, buffering each vertex from the others. It prevents bankers from capturing monetary policy and politicians from inflating away debt."},
{num:43,title:"Complete Credit Architecture",cat:"J",ch:"Integration",Comp:G43,bluf:"Eight-step narrative from trade settlement through clearing, banking, credit multiplication, power crystallisation, Minsky cycle, crisis, and tripartite resolution. The complete argument chain."},
{num:44,title:"Credit Within Goldilocks Framework",cat:"J",ch:"Integration",Comp:G44,bluf:"Credit is the temporal extension of the search function. Currency resolves search in space. Credit resolves it in time. The Goldilocks Rate enables credit enables growth validates the rate."},
{num:45,title:"Minto Pyramid: Argument Structure",cat:"J",ch:"Integration",Comp:G45,bluf:"Three pillars: Origins (settlement→banks), Dynamics (multiplier→crisis), Governance (tripartite→resolution). All converge on: the Goldilocks Rate is the precondition for functioning credit markets."},
];

const CATS=[
{id:"H",label:"Origins",desc:"Settlement, receivables, clearing",count:5,expert:"Trade Settlement Expert"},
{id:"I",label:"Tripartite Power",desc:"Bankers / Politicians / Populace",count:7,expert:"Political Economy Expert"},
{id:"J",label:"Integration",desc:"Minto structure, book fit",count:3,expert:"Architecture Expert"},
];

export default function CreditPowerGraphics(){
const[cat,setCat]=useState("H");
const[open,setOpen]=useState(null);
const[showAll,setShowAll]=useState(false);
const items=showAll?ALL:ALL.filter(g=>g.cat===cat);

return(
<div style={{fontFamily:F.n,background:C.bg,minHeight:"100vh",padding:"28px 16px"}}>
<div style={{maxWidth:740,margin:"0 auto"}}>
<div style={{fontSize:10,letterSpacing:3,color:C.mu,fontWeight:600,textTransform:"uppercase"}}>The Goldilocks Rate · Credit Governance & Origins</div>
<div style={{fontSize:22,fontWeight:700,fontFamily:F.s,color:C.dk,marginTop:4,lineHeight:1.2}}>15 Graphics: The Social Architecture of Credit</div>
<div style={{fontSize:12,color:C.md,marginTop:6,lineHeight:1.6,maxWidth:620}}>
Credit begins invisibly in trade settlement. It formalises through clearing houses into banks. Its crises are resolved by the relative power of three social entities — bankers, politicians, and the populace. Per Calomiris & Haber's <em>Fragile by Design</em>.
</div>

<div style={{display:"flex",gap:8,marginTop:16,flexWrap:"wrap"}}>
<button onClick={()=>{setShowAll(false);setCat("H");setOpen(null);}} style={{padding:"6px 12px",fontSize:11,background:!showAll?C.ac:C.pl,color:!showAll?"#fff":C.md,border:"none",borderRadius:4,cursor:"pointer",fontWeight:600}}>By Category</button>
<button onClick={()=>{setShowAll(true);setOpen(null);}} style={{padding:"6px 12px",fontSize:11,background:showAll?C.ac:C.pl,color:showAll?"#fff":C.md,border:"none",borderRadius:4,cursor:"pointer",fontWeight:600}}>All 15</button>
</div>

{!showAll&&(
<div style={{display:"flex",gap:0,marginTop:12,borderBottom:`1px solid ${C.lt}`}}>
{CATS.map(c=>(
<button key={c.id} onClick={()=>{setCat(c.id);setOpen(null);}} style={{padding:"8px 14px",fontSize:11,cursor:"pointer",background:"none",border:"none",borderBottom:cat===c.id?`2px solid ${C.ac}`:"2px solid transparent",color:cat===c.id?C.dk:C.md,fontWeight:cat===c.id?600:400,whiteSpace:"nowrap",marginBottom:-1}}>{c.id}. {c.label} <span style={{fontSize:9,color:C.mu}}>({c.count})</span></button>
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
Sources: Calomiris & Haber, <em>Fragile by Design</em> (2014) · Dalio, <em>Principles for Navigating Big Debt Crises</em> (2018) · Federal Reserve Flow of Funds · BIS · Network Capital (SSRN 3281845)<br/>
15 MECE graphics: Origins (5) · Tripartite Power (7) · Integration (3)
</div>
</div></div>);
}
