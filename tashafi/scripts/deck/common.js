const fs = require("fs");
const pptxgen = require("pptxgenjs");
const React = require("react");
const RDS = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa");
const SKILL = "/root/.claude/skills/synced/d4dd6dc9-718d-4367-a2c0-9935a760cc9e_87b69aaf-185c-49fc-97ac-ab24a03b6515/pptx";
const { applyTheme } = require(SKILL + "/scripts/apply_theme.js");

const H = { navy: "13293D", teal: "0E7C7B", deep: "0B4F6C", light: "EEF4F7", gold: "D9A21B", mint: "8FC7CC", red: "B83B3B", grey: "6C7A89", white: "FFFFFF" };
const THEME = {
  name: "Makeen Health", headFontFace: "Arial", bodyFontFace: "Arial",
  colors: { dk1: H.navy, lt1: H.white, dk2: H.deep, lt2: H.light, accent1: H.teal, accent2: H.gold, accent3: H.deep,
    accent4: H.mint, accent5: H.red, accent6: H.grey, hlink: H.teal, folHlink: H.grey },
};

const R = JSON.parse(fs.readFileSync(__dirname + "/../rep.json", "utf8"));
const SN = JSON.parse(fs.readFileSync(__dirname + "/../snap.json", "utf8"));
const YRS = ["2027", "2028", "2029", "2030", "2031", "2032", "2033"];
const A = (k) => R["a_" + k].slice(0, 7);
const M = (v, d = 1) => (v / 1e6).toFixed(d);

async function icon(name, color = H.white) {
  const svg = RDS.renderToStaticMarkup(React.createElement(fa[name], { color: "#" + color, size: 256 }));
  const buf = await sharp(Buffer.from(svg)).resize(256, 256).png().toBuffer();
  return "image/png;base64," + buf.toString("base64");
}

function makePres(title) {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";
  pres.title = title; pres.author = "Makeen"; pres.company = "Makeen";
  pres.theme = { headFontFace: "Arial", bodyFontFace: "Arial" };
  pres.rtlMode = true;
  const C = pres.SchemeColor;
  pres.defineSlideMaster({
    title: "DARK", background: { color: H.navy },
    objects: [
      { text: { text: "مكين النماء للخدمات المتكاملة وحلول الأعمال", options: { x: 0.6, y: 5.0, w: 8.8, h: 0.3, fontSize: 10, color: H.mint, align: "right", rtlMode: true } } },
      { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 1.3, w: 8.8, h: 1.3, fontSize: 36, bold: true, color: C.background1, align: "right", valign: "bottom", rtlMode: true, margin: 0 }, text: "" } },
      { placeholder: { options: { name: "body", type: "body", x: 0.6, y: 2.75, w: 8.8, h: 2.0, fontSize: 16, color: C.accent4, align: "right", valign: "top", rtlMode: true, margin: 0 }, text: "" } },
    ],
  });
  pres.defineSlideMaster({
    title: "COVER", background: { color: H.navy },
    objects: [
      { image: { path: __dirname + "/../photos/ext_day.jpg", x: 0, y: 0, w: 4.2, h: 5.625, sizing: { type: "cover", w: 4.2, h: 5.625 }, altText: "واجهة مجمع تشافي الطبي" } },
      { text: { text: "مكين النماء للخدمات المتكاملة وحلول الأعمال", options: { x: 4.6, y: 5.0, w: 4.9, h: 0.3, fontSize: 10, color: H.mint, align: "right", rtlMode: true } } },
      { placeholder: { options: { name: "title", type: "title", x: 4.6, y: 1.0, w: 4.9, h: 1.9, fontSize: 32, bold: true, color: C.background1, align: "right", valign: "bottom", rtlMode: true, margin: 0 }, text: "" } },
      { placeholder: { options: { name: "body", type: "body", x: 4.6, y: 3.05, w: 4.9, h: 1.7, fontSize: 15, color: C.accent4, align: "right", valign: "top", rtlMode: true, margin: 0 }, text: "" } },
    ],
  });
  pres.defineSlideMaster({
    title: "CONTENT", background: { color: H.white }, margin: [0.5, 0.5, 0.5, 0.5],
    objects: [
      { text: { text: "مجمع تشافي الطبي | سري", options: { x: 5.5, y: 5.2, w: 4, h: 0.3, fontSize: 9, color: H.grey, align: "right", rtlMode: true } } },
      { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.28, w: 9, h: 0.7, fontSize: 26, bold: true, color: C.text1, align: "right", valign: "middle", rtlMode: true, margin: 0 }, text: "" } },
    ],
    slideNumber: { x: 0.45, y: 5.2, w: 0.5, h: 0.3, fontSize: 9, color: H.grey },
  });
  return { pres, C };
}

function makeHelpers(pres, C) {
  let n = 0;
  const id = (p) => `${p}_${++n}`;
  const T = (s, text, o = {}) => s.addText(text, {
    isTextBox: true, rtlMode: true, align: o.align || "right", valign: o.valign || "top",
    x: o.x, y: o.y, w: o.w, h: o.h, fontSize: o.size || 14, bold: o.bold, italic: o.italic,
    color: o.color || C.text1, margin: o.margin ?? 0.05, paraSpaceAfter: o.psa, objectName: id(o.name || "text"),
  });
  const bullets = (s, items, o = {}) => s.addText(items.map((t, i) => ({
    text: t, options: { bullet: { indent: 14 }, breakLine: i < items.length - 1, rtlMode: true, align: "right" },
  })), { isTextBox: true, rtlMode: true, align: "right", valign: "top", x: o.x, y: o.y, w: o.w, h: o.h,
    fontSize: o.size || 14, color: o.color || C.text1, paraSpaceAfter: 6, margin: 0.05, objectName: id("bullets") });
  const box = (s, x, y, w, h, fill, o = {}) => s.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x, y, w, h, rectRadius: 0.08, fill: { color: fill }, line: o.line ? { color: o.line, width: 1 } : { type: "none" },
    shadow: o.shadow ? { type: "outer", color: "000000", opacity: 0.12, blur: 6, offset: 2, angle: 90 } : undefined, objectName: id("card"),
  });
  const circleIcon = (s, x, y, d, data, fill) => {
    s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: fill || C.accent1 }, line: { type: "none" }, objectName: id("iconbg") });
    s.addImage({ data, x: x + d * 0.25, y: y + d * 0.25, w: d * 0.5, h: d * 0.5, objectName: id("icon"), altText: "" });
  };
  const stat = (s, x, y, w, h, value, label, o = {}) => {
    box(s, x, y, w, h, o.fill || C.background2);
    T(s, value, { x: x + 0.1, y: y + 0.12, w: w - 0.2, h: h * 0.5, size: o.vsize || 30, bold: true, color: o.vcolor || C.accent1, align: "center", valign: "middle", name: "stat" });
    T(s, label, { x: x + 0.1, y: y + h * 0.58, w: w - 0.2, h: h * 0.36, size: o.lsize || 12, color: o.lcolor || C.text2, align: "center", name: "statlabel" });
  };
  // RTL table: first logical column is placed on the right
  const table = (s, rows, o) => {
    const colW = [...o.colW].reverse();
    const body = rows.map((r, ri) => [...r].reverse().map((c) => ({
      text: String(c), options: {
        rtlMode: true, align: o.alignAll || "right", valign: "middle", fontSize: o.size || 12,
        bold: ri === 0 || (o.boldRows || []).includes(ri), color: ri === 0 ? H.white : H.navy,
        fill: { color: ri === 0 ? H.deep : (o.hiRows || []).includes(ri) ? H.light : H.white },
      },
    })));
    s.addTable(body, { x: o.x, y: o.y, w: colW.reduce((a, b) => a + b, 0), colW, rowH: o.rowH || 0.34,
      border: { type: "solid", pt: 0.75, color: "C9D6DF" }, margin: [0.03, 0.08, 0.03, 0.08], objectName: id("table") });
  };
  const chartBase = (title) => ({
    showTitle: true, title, titleFontSize: 12, titleColor: H.navy, titleFontFace: "+mn-lt",
    catAxisLabelColor: H.grey, valAxisLabelColor: H.grey, catAxisLabelFontSize: 10, valAxisLabelFontSize: 9,
    catAxisLabelFontFace: "+mn-lt", valAxisLabelFontFace: "+mn-lt", dataLabelFontFace: "+mn-lt",
    valGridLine: { color: "E3EAF0", size: 0.5 }, catGridLine: { style: "none" },
    showValue: true, dataLabelFontSize: 9, dataLabelColor: H.navy, dataLabelFormatCode: "0.0",
    legendFontFace: "+mn-lt", legendFontSize: 10, legendColor: H.navy,
  });
  return { T, bullets, box, circleIcon, stat, table, chartBase };
}

async function finish(pres, file) {
  await pres.writeFile({ fileName: file });
  await applyTheme(file, THEME);
  console.log("ok", file);
}

module.exports = { H, THEME, R, SN, YRS, A, M, icon, makePres, makeHelpers, finish };
