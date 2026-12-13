// Run with node verify.mjs. No external libraries.
// Finite verification only. This cannot check the global modular theorems.
function assert(ok, label) {
  if (!ok) throw Error("Failed: " + label);
}
function same(x,y,label) {
  assert(JSON.stringify(x)===JSON.stringify(y),label+" "+JSON.stringify(x));
}
const seq=n=>Array.from({length:n},(_,i)=>i);
const sorted=s=>[...s].sort((a,b)=>a-b);
const mod=(x,p)=>(x%p+p)%p;
function chi(x,p) {
  let y=1;
  for(let k=0;k<(p-1)/2;k++) y=mod(y*x,p);
  return y===p-1?-1:y;
}
// FNS, after Lemma 2.3. Coefficient order a1,a2,a3,a4,a6.
const labels=["27a1","54a1","96a1","288a1","864a1","864b1","864c1"];
const refs=[[0,0,1,0,-7],[1,-1,0,12,8],[0,1,0,-2,0],[0,0,0,3,0],
            [0,0,0,-3,6],[0,0,0,-24,48],[0,0,0,24,-16]];
const table={
  5:[0,3,2,-4,-1,2,-2],7:[-1,-1,-4,0,-3,-3,1],
  11:[0,-3,4,0,3,-6,-2],13:[5,-4,-2,-6,0,-3,1],
  17:[0,0,-6,-8,4,-2,-6],19:[-7,2,-4,0,-6,3,-5]
};
function direct([a,b,c,d,e],q) {
  let t=q; // q+1 minus the point at infinity
  for(let x=0;x<q;x++) for(let y=0;y<q;y++)
    if((y*y+a*x*y+c*y-x*x*x-b*x*x-d*x-e)%q===0) t--;
  return t;
}
function viaDiscriminant([a,b,c,d,e],q) {
  let t=0;
  for(let x=0;x<q;x++) t-=chi((a*x+c)**2+4*(x**3+b*x*x+d*x+e),q);
  return t;
}
function possible(q) {
  const good=new Set();
  for(let u=0;u<q;u++) for(let v=0;v<q;v++) {
    if((u**3+v**4)%q===0){
      if(u===0&&v===0)continue;
      const h=seq(q).find(x=>(u*x-v*v)%q===0);
      assert((h*h+u)%q===0&&(h**3+v*v)%q===0,"node");
      assert(chi(3*h,q)===chi(-3,q),"splitting character");
      continue;
    }
    const t=direct([0,0,0,3*u,-2*v*v],q);
    let a=0;
    for(let x=0;x<q;x++)a-=chi(x**3+3*u*x-2*v*v,q);
    assert(a===t,"independent Frey count");
    good.add(t);
  }
  return sorted(good);
}
const twists=[-6,-3,-2,-1,1,2,3,6];
// FNS Tables 1 and 2, allowing supersets where convenient.
const initial=[[-2,6],[1,-3],[-3,6],twists,twists,twists,[-6,-2,2,6]];
let pairs=initial.flatMap((ds,i)=>ds.map(d=>[i,d]));
const sizes=[],T={};
for(const q of [5,7,11,13,17,19]) {
  const traces=refs.map(e=>direct(e,q));
  same(traces,refs.map(e=>viaDiscriminant(e,q)),"independent reference counts");
  same(traces,table[q],"reference table at "+q);
  T[q]=possible(q);
  const all=[...T[q],(q+1)*chi(-3,q)];
  if(q<=7) assert(Math.max(...traces.map(Math.abs))<=4,"small trace bound");
  pairs=pairs.filter(([i,d])=>all.includes(chi(d,q)*traces[i]));
  sizes.push(pairs.length);
  console.log(q,"reference",traces,"good traces",T[q],"survivors",pairs.length);
}
same(sizes,[29,19,17,16,14,13],"successive counts");
same(pairs,[[0,-2],[0,6],...twists.map(d=>[3,d]),[4,-3],[5,-6],[6,2]],"final pairs");
same(labels.filter((_,i)=>table[5][i]%2===0&&table[7][i]%2===0),
     ["96a1","288a1"],"rational 2-torsion");
same(T[7],[-5,-3,0,1,2,4],"trace set at 7");
same(T[17],[-8,-7,-6,-4,-3,-2,-1,0,2,3,4,5,8],"trace set at 17");
same(sorted(new Set(seq(9).map(x=>x*x%9))),[0,1,4,7],"squares mod 9");
for(const [d,q,t] of [[-3,7,-4],[6,17,6]]) {
  assert(chi(d,q)*table[q][2]===t&&!T[q].includes(t),"96a1 twist "+d);
}
for(const parity of [0,1]) {
  const ds=twists.filter(d=>mod(d,2)===parity);
  assert(new Set(ds.map(d=>[chi(d,5),chi(d,7)].join(","))).size===ds.length,"fix twist");
  for(const d of ds) for(const e of ds) if(chi(d,5)===chi(e,5))
    assert(Math.abs(d)===Math.abs(e),"288 twists");
}

// For the small singleton exponents use actual congruences, including q=p.
// A multiplicative value may occur, so include it even at q=p.
for(const p of [19,23,29,31,37]) {
  let candidates=initial.flatMap((ds,i)=>ds.map(d=>[i,d]));
  const ns=[];
  for(const q of [5,7,11,13,17,19]) {
    const possibleT=[...T[q],chi(-3,q)*(q+1)];
    candidates=candidates.filter(([i,d])=>possibleT.some(t=>
      (t-chi(d,q)*table[q][i])%p===0));
    ns.push(candidates.length);
  }
  same(ns,sizes,"congruence counts at "+p);
  same(candidates,pairs,"final pairs at "+p);
}
for(const z of [2,17,65,113]) assert(!Number.isInteger(Math.sqrt(z)),"PSS absolute z");
console.log("Small-prime extensions checked.");

// All subsets of the reduced residues modulo 24.
const units=[1,5,7,11,13,17,19,23];
const two=r=>[1,7].includes(r%8)?1:-1;
const three=r=>[1,11].includes(r%12)?1:-1;
const rows=[r=>r%3===2,r=>r%4===3,r=>two(r)===three(r),r=>three(r)===1].map(f=>units.filter(f));
same(rows,[[5,11,17,23],[7,11,19,23],[1,5,19,23],[1,11,13,23]],"residue rows");
const subsets=seq(256).map(m=>units.filter((_,i)=>m&(1<<i)));
const ok=S=>rows.some(R=>S.every(r=>R.includes(r)));
const obstructions=[[1,7],[1,17],[5,7],[5,13],[7,13],[7,17],[13,17],[13,19],[17,19],
                    [1,5,11],[1,11,19],[5,11,19]];
for(const S of subsets) {
  const bad=obstructions.some(T=>T.every(r=>S.includes(r)));
  assert(bad!==ok(S),"obstruction list "+S);
  if(!ok(S)&&S.every(r=>ok(S.filter(t=>t!==r))))
    assert(obstructions.some(T=>String(T)===String(S)),"minimality");
}
for(const S of obstructions)
  assert(!ok(S)&&S.every(r=>ok(S.filter(t=>t!==r))),"minimal "+S);
assert(73*79===5767&&73*53*59===228271,"examples");
console.log("All 256 subsets and 12 minimal exclusions checked.");

// Positive-square argument, and inputs to the conditional bound.
for(const i of [0,4,5,6])assert([5,7].some(q=>table[q][i]%2!==0),"odd trace");
for(const i of [3,4,5,6]) assert(chi(table[5][i]**2-20,3)===-1,"irreducible mod 3");
for(const i of [0,3,4,5,6]){
  const [a,b,c,d,e]=refs[i];
  assert(a===0&&b===0,"short model");
  const disc=-4*(16*d)**3-27*(64*e+16*c*c)**2;
  const sf=i===4?-6:-3;
  assert(Number.isInteger(Math.sqrt(disc/sf)),"cubic discriminant "+i);
}
for(let u=0;u<7;u++) for(let v=0;v<7;v++)for(let t=1;t<7;t++){
  if((u**3+v**4-t*t)%7!==0)continue;
  const factors=[mod(v*v+t,7),mod(v*v-t,7)];
  const cubes=seq(7).map(x=>mod(x**3,7));
  if(![2,4].some(k=>cubes.some(c=>k*c%7===factors[0])&&
                         cubes.some(c=>(8/k)*c%7===factors[1])))continue;
  // At 7 it is possible that one factor is zero.
  assert(direct([0,0,0,3*u,-2*v*v],7)%2!==0,"positive square parity at 7");
}
const mul=([a,b,c,d],[x,y,z,t])=>[a*x+b*z,a*y+b*t,c*x+d*z,c*y+d*t].map(n=>n%3);
for(const x of [1,2]) for(const y of [1,2]) {
  const G=new Map([["1,0,0,1",[1,0,0,1]]]);
  for(const A of G.values()) for(const B of [[1,x,0,1],[1,0,y,1]]) {
    const C=mul(A,B);G.set(String(C),C);
  }
  assert(G.size===24&&G.has("0,2,1,0"),"SL2 over F3");
}
for(const [D,c] of [[96,7],[72,7],[12,6]])
  assert(Math.log(6*D)+5/8+5/(4*D)<c,"height constant");

// Check the quotient used to lower the degree in the R3 estimate.
// Identify a partition into two pairs by the partner of 0.
function perms(xs) {
  return xs.length ? xs.flatMap(i=>perms(xs.filter(j=>j!==i)).map(a=>[i,...a])) : [[]];
}
function sign(s) {
  let t=1;
  for(let i=0;i<s.length;i++)for(let j=i+1;j<s.length;j++)if(s[i]>s[j])t=-t;
  return t;
}
function onPartitions(s) {
  return [1,2,3].map(i=>{
    const j=s.indexOf(0);
    if(j===0)return s[i];
    if(j===i)return s[0];
    return s[6-j-i];
  });
}
let lifts=0;
for(const s of perms(seq(4))) {
  const t=onPartitions(s);
  assert(sign(s)===sign(t),"sign descends to S3");
  if(t.every((v,i)=>v!==i+1)) {
    assert(s.filter((v,i)=>v===i).length===1&&sign(s)===1,"3-cycle lift");
    lifts++;
  }
}
assert(lifts===8,"all 8 lifts of the two 3-cycles");
console.log("Auxiliary projective group and degree constants checked.");

// Exact small tests of the Mobius split. This does not test an asymptotic theorem.
function prime(n) {
  if(n<2)return false;
  for(let i=2;i*i<=n;i++)if(n%i===0)return false;
  return true;
}
function mu(n) {
  let m=1;
  for(let i=2;i*i<=n;i++)if(n%i===0) {
    n/=i;if(n%i===0)return 0;m=-m;
  }
  return n===1?m:-m;
}
for(const h of [2,2400]) {
  let count=0;
  for(let m=801;m<=1600;m++) {
    if(!prime(Math.abs(m-h))||[2,3,5,7].some(q=>m%q===0))continue;
    count++;
    const ps=seq(m+1).filter(q=>prime(q)&&m%q===0);
    const expected=ps.length===1?BigInt(ps[0]):1n;
    for(const D of [7,17,44,53]) {
      let pos=1n,neg=1n;
      function term(d,k) {
        const t=mu(d);
        if(t>0)pos*=BigInt(k);
        if(t<0)neg*=BigInt(k);
      }
      for(let d=1;d<=D;d++)if(m%d===0)term(d,m/d);
      for(let k=2;k*D<m;k++)if(m%k===0)term(m/k,k);
      assert(pos===expected*neg,"Mobius identity");
    }
  }
  assert(count>0,"nonempty test");console.log("h",h,"integers checked at four cutoffs",count);
}
console.log("All finite checks passed.");
