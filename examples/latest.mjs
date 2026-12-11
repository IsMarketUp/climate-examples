// Node.js 18 or later: node examples/latest.mjs
const res = await fetch("https://ismarketup.com/api/climate");
const climate = await res.json();

console.log(`${climate.date}: ${climate.value} (${climate.label.en})`);
console.log(climate.attribution);
