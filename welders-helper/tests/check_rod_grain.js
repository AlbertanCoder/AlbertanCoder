// The rod must not look like it's turning (Shad 17 Dec): its flux grain is pinned to the rod, not to the world, and nothing on it creeps round with time.
//   node tests/check_rod_grain.js
const fs=require("fs"),path=require("path");const s=fs.readFileSync(path.join(__dirname,"../concepts/site/play/hood.js"),"utf8");
const i=s.indexOf("M.rod=[0,1].map("),j=s.indexOf("stingBuild();",i),sh=s.slice(i,j);let bad=[];
if(i<0||j<0)bad.push("rod shader not found");
if(/(fb|ns)\(\s*vP\./.test(sh))bad.push("grain is sampled from the world position (vP), so it slides over the rod as the hand moves");
if(/\buT\b/.test(sh))bad.push("something on the rod changes with the clock (uT)");
if(!/uLen-/.test(sh))bad.push("grain is not measured from the stinger end (uLen)");
console.log(bad.length?"FAIL: "+bad.join("; "):"rod grain is pinned to the rod, nothing creeps round it  PASS");process.exit(bad.length?1:0);
