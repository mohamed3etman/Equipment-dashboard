const { H, R, SN, YRS, A, M, icon, makePres, makeHelpers, finish } = require("./common");

(async () => {
  const { pres, C } = makePres("مقترح شراكة تشغيل مجمع تشافي الطبي");
  const { T, bullets, box, circleIcon, stat, table, chartBase } = makeHelpers(pres, C);
  const D = R.dash;
  const rev = A("صافي الإيراد"), eb = A("EBITDA (قبل حصة المالك وأتعاب الإدارة)"), own = A("إجمالي ما يستلمه المالك");
  const ownCash = D["إجمالي ما يستلمه المالك"], ownTot = ownCash + 7e6;
  const ic = {
    building: await icon("FaBuilding"), coins: await icon("FaCoins"), tie: await icon("FaUserTie"),
    shield: await icon("FaShieldAlt"), bank: await icon("FaUniversity"), file: await icon("FaFileAlt"),
    gavel: await icon("FaBalanceScale"), key: await icon("FaKey"), users: await icon("FaUsers"),
  };
  const sec = (t) => pres.addSection({ title: t });

  // 1 Title
  sec("المقدمة");
  let s = pres.addSlide({ masterName: "COVER", sectionTitle: "المقدمة" });
  s.addText("شراكة لتشغيل مجمع تشافي الطبي", { placeholder: "title" });
  s.addText("مقترح إدارة وتشغيل لمدة 7 سنوات (2027–2033) مقدّم إلى مالك المجمع\nديسمبر 2026", { placeholder: "body" });
  s.addNotes("افتتاح: الهدف تحويل أصل مجهّز ومتوقف إلى مجمع يعمل ويحقق دخلاً للمالك من 2028، دون أن يضخ المالك أي أموال إضافية.");

  // 2 Situation
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "المقدمة" });
  s.addText("الوضع اليوم: أصل مجهّز لا يدرّ دخلاً", { placeholder: "title" });
  stat(s, 6.7, 1.25, 2.8, 1.5, "6.5 مليون", "صُرفت على التجهيز");
  stat(s, 3.6, 1.25, 2.8, 1.5, "1.0 مليون", "إيجار سنوي بلا إيراد", { vcolor: C.accent5 });
  stat(s, 0.5, 1.25, 2.8, 1.5, "7 ملايين", "التزام إيجار متبقٍ (7 سنوات)", { vcolor: C.accent5 });
  T(s, "ما يلزم لتحويله إلى مجمع عامل", { x: 0.5, y: 3.0, w: 9, h: 0.4, size: 16, bold: true, color: C.text2 });
  bullets(s, [
    "ترخيص المجمع من وزارة الصحة واستكمال تجديد بلدي والدفاع المدني",
    "نظام معلومات صحي وربط شبكي بين الأدوار وربط مع شركات التأمين",
    "فريق طبي وإداري كامل ورأس مال تشغيلي يغطي سنة التأسيس",
  ], { x: 0.5, y: 3.45, w: 9, h: 1.5 });
  s.addNotes("نقدم الصورة بموضوعية: المجمع جاهز بنسبة كبيرة، والفجوة في الترخيص والأنظمة والفريق ورأس المال، وهذه بالضبط ما يقدمه المقترح.");

  // 3 Two options
  sec("المقترح");
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "المقترح" });
  s.addText("خياران أمام المالك خلال السنوات السبع", { placeholder: "title" });
  box(s, 5.1, 1.2, 4.4, 3.7, C.background2);
  T(s, "إبقاء الوضع الحالي", { x: 5.3, y: 1.35, w: 4.0, h: 0.4, size: 18, bold: true, color: C.text2 });
  T(s, "(7.0) مليون", { x: 5.3, y: 1.85, w: 4.0, h: 0.8, size: 36, bold: true, color: C.accent5 });
  bullets(s, ["إيجار مستمر بلا أي دخل", "أصل متوقف تتقادم أجهزته", "تراخيص منتهية تزداد كلفة تجديدها"], { x: 5.3, y: 2.8, w: 4.0, h: 1.8 });
  box(s, 0.5, 1.2, 4.4, 3.7, C.accent1);
  T(s, "الشراكة مع مكين", { x: 0.7, y: 1.35, w: 4.0, h: 0.4, size: 18, bold: true, color: C.background1 });
  T(s, `+${M(ownTot)} مليون`, { x: 0.7, y: 1.85, w: 4.0, h: 0.8, size: 36, bold: true, color: C.background1 });
  bullets(s, [`${M(ownCash)} مليون نقداً للمالك`, "7 ملايين إيجار يتحملها التشغيل", "يعود المجمع المرخّص العامل للمالك بعد 7 سنوات"],
    { x: 0.7, y: 2.8, w: 4.0, h: 1.8, color: C.background1 });
  s.addNotes("الفرق بين الخيارين نحو 20 مليون ريال لصالح الشراكة في السيناريو الأساسي.");

  // 4 Partnership model
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "المقترح" });
  s.addText("نموذج الشراكة: ثلاثة أطراف ودور واضح لكل طرف", { placeholder: "title" });
  [[6.7, ic.building, "المالك (تشافي)", "يقدّم الأصل المجهّز وعقد الإيجار والكيان النظامي، ويبقى صاحب الترخيص"],
   [3.6, ic.coins, "المستثمرون", "يموّلون 4.5 مليون رأس مال تشغيلي على دفعتين، تغطي عجز سنة التأسيس"],
   [0.5, ic.tie, "مكين (المشغّل)", "الترخيص والتوظيف والتشغيل والأنظمة والتسويق؛ أتعابها مؤجلة حتى استرداد المستثمرين"],
  ].forEach(([x, im, h, b]) => {
    box(s, x, 1.2, 2.8, 3.3, C.background2);
    circleIcon(s, x + 0.95, 1.45, 0.9, im, C.accent1);
    T(s, h, { x: x + 0.15, y: 2.5, w: 2.5, h: 0.45, size: 17, bold: true, align: "center", color: C.text1 });
    T(s, b, { x: x + 0.2, y: 3.0, w: 2.4, h: 1.7, size: 13, align: "center", color: C.text2 });
  });

  // 5 Launch plan
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "المقترح" });
  s.addText("افتتاح خلال 60 يوماً وتشغيل على ثلاث مراحل", { placeholder: "title" });
  const steps = [["يناير 2027", "التوقيع، بدء الترخيص، التوظيف والأنظمة"], ["مارس 2027", "الافتتاح: صيدلية، رعاية عاجلة، أسنان، جلدية وليزر"],
    ["سبتمبر 2027", "المرحلة 2: نساء وولادة، أطفال، عيون، باطنة"], ["2028", "الجراحة، التعادل التشغيلي، التحضير للاعتماد"]];
  s.addShape(pres.shapes.LINE, { x: 1.0, y: 2.05, w: 8.0, h: 0, line: { color: H.mint, width: 2 }, objectName: "timeline" });
  steps.forEach(([d, t], i) => {
    const x = 7.35 - i * 2.25;
    s.addShape(pres.shapes.OVAL, { x: x + 0.6, y: 1.8, w: 0.5, h: 0.5, fill: { color: i === 1 ? H.gold : H.teal }, line: { color: H.white, width: 2 }, objectName: `dot${i}` });
    T(s, String(i + 1), { x: x + 0.6, y: 1.8, w: 0.5, h: 0.5, size: 14, bold: true, color: C.background1, align: "center", valign: "middle", margin: 0 });
    T(s, d, { x, y: 2.5, w: 1.7, h: 0.4, size: 15, bold: true, align: "center", color: C.text1 });
    T(s, t, { x: x - 0.1, y: 2.95, w: 1.9, h: 1.2, size: 12, align: "center", color: C.text2 });
  });
  box(s, 0.5, 4.25, 9, 0.7, C.background2);
  T(s, "نبدأ بالخدمات النقدية سريعة الدوران لتسريع التدفق النقدي، ونضيف التخصصات عند اقتراب التعادل واكتمال عقود التأمين", { x: 0.7, y: 4.3, w: 8.6, h: 0.6, size: 13, color: C.text2, valign: "middle" });

  // 6 Growth chart
  sec("الأرقام");
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "الأرقام" });
  s.addText(`نمو متوقع إلى نحو ${Math.round(rev[3] / 1e6)} مليون إيراد بحلول 2030`, { placeholder: "title" });
  s.addChart(pres.charts.BAR, [
    { name: "صافي الإيراد", labels: YRS, values: rev.map((v) => +(v / 1e6).toFixed(1)) },
    { name: "EBITDA", labels: YRS, values: eb.map((v) => +(v / 1e6).toFixed(1)) },
  ], { x: 0.4, y: 1.1, w: 6.3, h: 3.9, barDir: "col", barGrouping: "clustered", chartColors: [H.teal, H.gold], showLegend: true, legendPos: "b",
    ...chartBase("مليون ريال"), dataLabelPosition: "outEnd", objectName: "growth_chart" });
  stat(s, 7.0, 1.2, 2.5, 1.15, `${(D["هامش EBITDA 2030"] * 100).toFixed(0)}%`, "هامش EBITDA عند النضج", { vsize: 26 });
  stat(s, 7.0, 2.5, 2.5, 1.15, "2028", "أول سنة تشغيلية مربحة", { vsize: 26 });
  stat(s, 7.0, 3.8, 2.5, 1.15, "2027", "سنة تأسيس بعجز يموّله المستثمرون", { vsize: 26, vcolor: C.accent5 });

  // 7 What owner gets
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "الأرقام" });
  s.addText("ما يحصل عليه المالك", { placeholder: "title" });
  s.addChart(pres.charts.BAR, [{ name: "النقد المستلم", labels: YRS, values: own.map((v) => +(v / 1e6).toFixed(2)) }],
    { x: 0.4, y: 1.1, w: 4.9, h: 3.0, barDir: "col", chartColors: [H.teal], showLegend: false, ...chartBase("النقد السنوي للمالك (مليون ريال)"), dataLabelFormatCode: "0.0", dataLabelPosition: "outEnd", objectName: "owner_chart" });
  T(s, "نسبة من صافي الإيراد: 0% في 2027، 3% في 2028، 4% في 2029، 5% من 2030 + 25% من الأرباح الموزعة بعد استرداد المستثمرين", { x: 0.5, y: 4.2, w: 4.8, h: 0.8, size: 12, color: C.text2 });
  stat(s, 5.6, 1.2, 3.9, 1.1, `${M(ownCash)} مليون`, "نقداً خلال 7 سنوات", { vsize: 26 });
  stat(s, 5.6, 2.45, 3.9, 1.1, "7.0 مليون", "إيجار يتحمله التشغيل بدلاً من المالك", { vsize: 26 });
  box(s, 5.6, 3.7, 3.9, 1.25, C.accent1);
  T(s, `${M(ownTot)} مليون`, { x: 5.7, y: 3.75, w: 3.7, h: 0.65, size: 28, bold: true, color: C.background1, align: "center", valign: "middle" });
  T(s, `إجمالي المنفعة = ${(ownTot / 6.5e6).toFixed(1)}x قيمة التجهيز`, { x: 5.7, y: 4.4, w: 3.7, h: 0.45, size: 12, color: C.background1, align: "center" });

  // 8 Why investors first
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "الأرقام" });
  s.addText("لماذا يسترد المستثمرون أولاً؟", { placeholder: "title" });
  const c3 = SN["3"];
  table(s, [
    ["البند", "المالك", "المستثمرون"],
    ["المساهمة", "أصل مجهّز (صُرف سابقاً)", "4.5 مليون نقد جديد"],
    ["إجمالي المنفعة (7 سنوات)", `${M(ownTot)} مليون`, `${M(D["إجمالي التوزيعات للمستثمر"])} مليون`],
    ["المضاعف على المساهمة", `${(ownTot / 6.5e6).toFixed(1)}x`, `${D["مضاعف رأس المال (MOIC)"].toFixed(2)}x`],
    ["في السيناريو المتحفظ", `${M(c3["إجمالي ما يستلمه المالك"])} مليون + 7 ملايين إيجار`, `يسترد ${M(c3["إجمالي التوزيعات للمستثمر"])} من 4.5 مليون`],
    ["بعد السنة السابعة", "يعود إليه المجمع العامل", "تنتهي حقوقهم"],
  ], { x: 0.5, y: 1.15, colW: [2.6, 3.3, 3.1], size: 12, rowH: 0.42, hiRows: [2, 3] });
  bullets(s, ["المستثمرون يتحملون الخسارة الأولى (عجز 2027 بالكامل)", "حصة المالك من الإيراد تُصرف من 2028 قبل توزيعات المستثمرين"],
    { x: 0.5, y: 4.0, w: 9, h: 0.9, size: 13 });

  // 9 Waterfall
  sec("الحوكمة");
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "الحوكمة" });
  s.addText("أولوية توزيع النقد", { placeholder: "title" });
  [["1", "المصروفات التشغيلية كاملة بما فيها الإيجار"], ["2", "حصة المالك من الإيراد، بسقف 50% من EBITDA مجتمعةً مع أتعاب مكين"],
   ["3", "الزكاة واحتياطي الصيانة واحتياطي سيولة 500 ألف"], ["4", "100% للمستثمرين حتى استرداد 4.5 مليون"],
   ["5", "سداد أتعاب مكين المؤجلة، ثم: 50% مستثمرون / 25% مكين / 25% مالك"]].forEach(([n, t], i) => {
    const y = 1.15 + i * 0.77;
    box(s, 0.5, y, 9, 0.62, i % 2 ? C.background1 : C.background2, { line: "D5E0E7" });
    s.addShape(pres.shapes.OVAL, { x: 8.85, y: y + 0.11, w: 0.4, h: 0.4, fill: { color: i === 1 ? H.gold : H.teal }, line: { type: "none" }, objectName: `wf${i}` });
    T(s, n, { x: 8.85, y: y + 0.11, w: 0.4, h: 0.4, size: 13, bold: true, color: C.background1, align: "center", valign: "middle", margin: 0 });
    T(s, t, { x: 0.7, y: y + 0.06, w: 8.0, h: 0.5, size: 14, valign: "middle" });
  });

  // 10 Governance
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "الحوكمة" });
  s.addText("الحوكمة وحماية حقوق المالك", { placeholder: "title" });
  [[ic.key, "الأصل والترخيص باسم تشافي", "تبقى تشافي المستأجر وصاحبة الترخيص طوال المدة"],
   [ic.bank, "حساب بنكي بتوقيع مزدوج", "حساب مخصص للمجمع وتقارير مالية شهرية"],
   [ic.users, "لجنة إشراف ربع سنوية", "المالك والمستثمرون ومكين، مع لوحة مؤشرات شهرية"],
   [ic.gavel, "مؤشرات أداء وحق إنهاء", "اتفاقية إدارة 7 سنوات بمؤشرات وحق إنهاء مشروط"],
  ].forEach(([im, h, b], i) => {
    const x = i % 2 ? 0.5 : 5.1, y = 1.2 + Math.floor(i / 2) * 1.85;
    box(s, x, y, 4.4, 1.65, C.background2);
    circleIcon(s, x + 3.55, y + 0.35, 0.7, im, C.accent1);
    T(s, h, { x: x + 0.2, y: y + 0.3, w: 3.2, h: 0.45, size: 16, bold: true });
    T(s, b, { x: x + 0.2, y: y + 0.8, w: 3.2, h: 0.75, size: 12, color: C.text2 });
  });

  // 11 Next steps
  sec("الخطوات التالية");
  s = pres.addSlide({ masterName: "DARK", sectionTitle: "الخطوات التالية" });
  s.addText("المطلوب من المالك للبدء", { placeholder: "title" });
  s.addText([
    { text: "توقيع خطاب نوايا يمنح مكين حق الإدارة الحصري", options: { bullet: { type: "number" }, breakLine: true } },
    { text: "تمكين فريق الترخيص من الوثائق والحسابات الحكومية", options: { bullet: { type: "number" }, breakLine: true } },
    { text: "معاينة فنية مشتركة خلال أسبوعين", options: { bullet: { type: "number" }, breakLine: true } },
    { text: "تأمين خيار تجديد عقد الإيجار مع مالك العقار", options: { bullet: { type: "number" } } },
  ], { placeholder: "body", paraSpaceAfter: 6 });

  await finish(pres, process.argv[2]);
})();
