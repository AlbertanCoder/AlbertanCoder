// scratch only: narrow the arc's heat and pressure widths (the TIG formulas' current terms, exponents .395 and .376) by K, then run a probe
const K = +process.env.K || .4, P = Math.pow;
Math.pow = (a, b) => (b === .395 || b === .376) ? K * P(a, b) : P(a, b);
process.argv.splice(1, 1); require(require('path').resolve(process.argv[1]));
