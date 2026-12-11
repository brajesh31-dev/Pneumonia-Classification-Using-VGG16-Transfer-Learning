"use strict";
const chart = document.getElementById("chart");
const status = document.getElementById("chart-status");
const ns = "http://www.w3.org/2000/svg";
let rows = [];
function element(tag, attrs, text) {
  const el = document.createElementNS(ns, tag);
  for (const [key, value] of Object.entries(attrs)) el.setAttribute(key, value);
  if (text !== undefined) el.textContent = text;
  chart.append(el);
  return el;
}
function draw(metric) {
  if (!rows.length) return;
  const left = 52, right = 660, top = 20, bottom = 240;
  const acc = metric === "accuracy";
  const min = acc ? 0.6 : 0;
  const max = acc ? 1 : Math.ceil(Math.max(...rows.flatMap(r => [r.loss, r.val_loss])) * 10) / 10;
  const px = i => left + (right-left)*i/(rows.length-1);
  const py = v => bottom - (bottom-top)*(v-min)/(max-min);
  chart.replaceChildren();
  chart.setAttribute("aria-label", "Recorded training and validation " + metric + " by epoch");
  for (let i=0;i<=4;i++) {
    const v = min+(max-min)*i/4;
    element("line",{x1:left,y1:py(v),x2:right,y2:py(v),stroke:"#294858"});
    element("text",{x:left-8,y:py(v)+4,"text-anchor":"end"},acc ? Math.round(v*100)+"%" : v.toFixed(2));
  }
  for (const i of [0,9,19,29]) {
    element("text",{x:px(i),y:bottom+22,"text-anchor":"middle"},String(rows[i].epoch));
  }
  for (const [key,color,dash] of [[metric,"#9ae8d5","none"],["val_"+metric,"#ffcb83","6 5"]]) {
    element("polyline",{points:rows.map((r,i)=>px(i)+","+py(r[key])).join(" "),fill:"none",stroke:color,"stroke-width":3,"stroke-dasharray":dash});
  }
  for (const id of ["accuracy","loss"]) document.getElementById(id).setAttribute("aria-pressed",String(id===metric));
  status.textContent = "Showing "+metric+" for "+rows.length+" recorded epochs.";
}
async function init() {
  try {
    const response = await fetch("baseline_history.csv");
    if (!response.ok) throw new Error("History unavailable");
    const lines = (await response.text()).trim().split(/\r?\n/);
    if (lines.shift() !== "epoch,accuracy,loss,val_accuracy,val_loss") throw new Error("Unexpected history schema");
    rows = lines.map(line => {
      const [epoch,accuracy,loss,val_accuracy,val_loss] = line.split(",").map(Number);
      return {epoch,accuracy,loss,val_accuracy,val_loss};
    });
    if (rows.length!==30 || rows.some((r,i)=>r.epoch!==i+1 || !Object.values(r).every(Number.isFinite))) throw new Error("Invalid history");
    for (const r of rows) {
      const tr = document.createElement("tr");
      for (const v of [r.epoch,r.accuracy.toFixed(4),r.val_accuracy.toFixed(4),r.loss.toFixed(4),r.val_loss.toFixed(4)]) {
        const td = document.createElement("td"); td.textContent = v; tr.append(td);
      }
      document.getElementById("history-table").append(tr);
    }
    for (const metric of ["accuracy","loss"]) document.getElementById(metric).addEventListener("click",()=>draw(metric));
    draw("accuracy");
  } catch (error) {
    rows = [];
    chart.replaceChildren();
    element("text",{x:30,y:50},"Recorded history could not be loaded.");
    status.textContent = "Chart unavailable; consult the results CSV in the source repository.";
  }
}
init();
