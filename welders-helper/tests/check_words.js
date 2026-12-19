// what you say for amps, turned into amps. node tests/check_words.js
const {parse}=require('../concepts/site/play/voice.js');let bad=0;
for(const[t,d,set]of[['down',-5],['Up.',5],['down down',-10],['up up up up up',25],['Up, up, up',15],['up five',5],['Up 5',5],['down two',-2],['down to',-2],['down too',-2],['Down 2',-2],['town',-5],['downtown',-10],['town down',-10],['down five down five',-10],['Down 5 down 5',-10],
 ['updown',0],['upup',10],['down ten',-10],['up by three',3],['down another five',-5],['up twelve',12],['up twenty five',25],['down to five',-5],['down to 95',0,95],['down to ninety five',0,95],['up to one twenty',0,120],['up to a hundred and ten',0,110],['up to 130',0,130],['down two up five',3],
 ['down five amps please',-5],['hey Griff how are you',0],['',0],['five',0],['down for',-4],['app',5],['Up up down',5]]){const r=parse(t);if(r.d!==d||(r.set??null)!==(set??null)){bad++;console.log('FAIL',JSON.stringify(t),r,'wanted',d,set)}}
for(const[t,step,d]of[['down',2,-2],['up up',2,4],['down',10,-10],['up five',2,5],['down two',10,-2],['down down down',5,-15]]){const r=parse(t,step);if(r.d!==d){bad++;console.log('FAIL step',step,JSON.stringify(t),r,'wanted',d)}}/* a bare up or down is the remote's step */
console.log(bad?'FAIL '+bad:'PASS');process.exit(bad?1:0);
