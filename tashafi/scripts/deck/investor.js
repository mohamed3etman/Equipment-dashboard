const { H, R, SN, YRS, A, M, icon, makePres, makeHelpers, finish } = require("./common");

(async () => {
  const { pres, C } = makePres("فرصة استثمارية: مجمع تشافي الطبي");
  const { T, bullets, box, circleIcon, stat, table, chartBase } = makeHelpers(pres, C);
  const D = R.dash;
  const rev = A("صافي الإيراد"), eb = A("EBITDA (قبل حصة المالك وأتعاب الإدارة)"), inv = A("التدفق للمستثمر (سالب = رأس المال)");
  let cum = 0; const invCum = inv.map((v) => (cum += v));
  const ic = {
    building: await icon("FaHospital"), map: await icon("FaMapMarkerAlt"), users: await icon("FaUsers"), tie: await icon("FaUserTie"),
    bank: await icon("FaUniversity"), gavel: await icon("FaBalanceScale"), chart: await icon("FaChartLine"), file: await icon("FaFileInvoiceDollar"),
  };
  const sec = (t) => pres.addSection({ title: t });
  const irr = (D["معدل العائد الداخلي IRR"] * 100).toFixed(0), moic = D["مضاعف رأس المال (MOIC)"].toFixed(2);

  // 1 Title
  sec("المقدمة");
  let s = pres.addSlide({ masterName: "COVER", sectionTitle: "المقدمة" });
  s.addText("فرصة استثمارية في مجمع طبي جاهز بجدة", { placeholder: "title" });
  s.addText("مجمع تشافي الطبي، شارع الأمير سلطان\n4.5 مليون ريال | 9 حصص × 500 ألف | ديسمبر 2026", { placeholder: "body" });

  // ---------- LOCATION & FACILITY
  sec("المجمع");
  const P = __dirname + "/../photos/";
  const photo = (sl, f, x, y, w, h, cap) => {
    sl.addImage({ path: P + f + ".jpg", x, y, w, h, sizing: { type: "cover", w, h }, altText: cap || "", objectName: "photo_" + f });
    if (cap) {
      sl.addShape(pres.shapes.RECTANGLE, { x, y: y + h - 0.34, w, h: 0.34, fill: { color: H.navy, transparency: 25 }, line: { type: "none" }, objectName: "cap_" + f });
      T(sl, cap, { x: x + 0.05, y: y + h - 0.34, w: w - 0.1, h: 0.34, size: 10, color: C.background1, align: "center", valign: "middle", margin: 0 });
    }
  };
  const floorSlide = (title, photos, head, items, note) => {
    const sl = pres.addSlide({ masterName: "CONTENT", sectionTitle: "المجمع" });
    sl.addText(title, { placeholder: "title" });
    box(sl, 6.75, 1.15, 2.75, 3.85, C.background2);
    T(sl, head, { x: 6.9, y: 1.3, w: 2.45, h: 0.45, size: 15, bold: true, color: C.accent1 });
    bullets(sl, items, { x: 6.9, y: 1.8, w: 2.45, h: 2.6, size: 12 });
    if (note) T(sl, note, { x: 6.9, y: 4.35, w: 2.45, h: 0.55, size: 10, italic: true, color: C.text2 });
    const n = photos.length, gap = 0.15, W = (6.05 - gap * (n - 1)) / n;
    photos.forEach(([f, cap], i) => photo(sl, f, 6.45 - (i + 1) * W - i * gap, 1.15, W, 3.85, cap));
    return sl;
  };

  // L1 location
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "المجمع" });
  s.addText("الموقع والمبنى", { placeholder: "title" });
  [["العنوان", "6611 شارع الأمير سلطان، حي السلامة، جدة"], ["الجوار", "سلطان مول، إكسترا، آيس لاند"],
   ["المبنى", "4 أدوار، 600 م² حسب رخصتي بلدي والدفاع المدني"], ["الواجهة", "صيدلية بمدخل مستقل على الشارع مباشرة"],
   ["الحركة الرأسية", "مصعد + درج رخامي بين الأدوار"], ["الحالة", "جديد ومجهّز، لم يُفتتح بعد"]].forEach(([k, v], i) => {
    const y = 1.15 + i * 0.64;
    box(s, 4.6, y, 4.9, 0.54, i % 2 ? C.background1 : C.background2, { line: "D5E0E7" });
    T(s, k, { x: 8.0, y: y + 0.04, w: 1.4, h: 0.46, size: 13, bold: true, color: C.accent1, valign: "middle" });
    T(s, v, { x: 4.7, y: y + 0.04, w: 3.3, h: 0.46, size: 12, valign: "middle" });
  });
  photo(s, "ext_day", 0.45, 1.15, 4.0, 3.75, "واجهة المجمع على شارع الأمير سلطان");

  // L1b street view
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "المجمع" });
  s.addText("الإطلالة: واجهة مباشرة على محور تجاري نشط", { placeholder: "title" });
  photo(s, "view_street", 0.45, 1.15, 5.9, 3.85, "المنظر من داخل المجمع");
  box(s, 6.55, 1.15, 2.95, 3.85, C.background2);
  T(s, "ما يراه المريض والمارّ", { x: 6.7, y: 1.3, w: 2.65, h: 0.45, size: 15, bold: true, color: C.accent1 });
  bullets(s, ["إطلالة مباشرة على شارع الأمير سلطان", "مطاعم ومحلات تجارية مجاورة تجذب حركة يومية", "مواقف سيارات أمامية", "واجهات زجاجية تمنح ظهوراً عالياً للعلامة"],
    { x: 6.7, y: 1.8, w: 2.65, h: 3.0, size: 12 });

  // L2 floors table
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "المجمع" });
  s.addText("توزيع الأدوار والخدمات", { placeholder: "title" });
  table(s, [
    ["الدور", "المكونات", "الجاهزية المرصودة"],
    ["الأرضي", "صيدلية بواجهة على الشارع + رعاية عاجلة + استقبال", "الصيدلية مجهزة بالكامل: رفوف، كاونتر، نقاط بيع"],
    ["الأول", "3 عيادات أسنان، 2 عيادة عيون، أشعة بانوراما وأشعة عامة", "وحدات أسنان وأجهزة عيون كاملة؛ البانوراما تحتاج تأهيل"],
    ["الثاني", "جلدية وتجميل، 3 غرف ليزر، قسم تعقيم", "أجهزة ليزر وتجميل موجودة"],
    ["الثالث", "نساء وولادة، أطفال، باطنة، جراحة، الإدارة", "عيادات مؤثثة؛ أجهزة مخزّنة تحتاج فحص"],
  ], { x: 0.5, y: 1.2, colW: [1.3, 4.0, 3.7], size: 12, rowH: 0.62 });
  T(s, "المصدر: معاينة ميدانية بالفيديو (نوفمبر 2026) ورخص المبنى؛ تُستكمل بمعاينة هندسية وطبية حيوية قبل التوقيع", { x: 0.5, y: 4.55, w: 9, h: 0.4, size: 10, italic: true, color: C.text2 });

  floorSlide("الدور الأرضي: الصيدلية والرعاية العاجلة",
    [["pharm_1", "صالة الصيدلية"], ["pharm_2", "رفوف العرض"], ["pharm_counter", "الاستقبال والكاونتر"]],
    "جاهز للتشغيل", ["صيدلية بواجهة ومدخل مستقل على الشارع", "رفوف وكاونتر ونقاط بيع مركّبة", "منطقة رعاية عاجلة واستقبال المرضى"],
    "يلزم: مخزون أولي وترخيص الصيدلية");
  floorSlide("الدور الأول: الأسنان والعيون والأشعة",
    [["f1_dental", "عيادة أسنان"], ["f1_dental2", "عيادة أسنان"], ["f1_eye", "عيادة عيون"], ["f1_opg", "غرفة البانوراما"]],
    "أعلى قيمة تجهيز", ["3 عيادات أسنان بوحدات كاملة", "2 عيادة عيون بأجهزة فحص", "غرفة أشعة بانوراما وأشعة عامة"],
    "يلزم: تأهيل البانوراما وترخيص الإشعاع");
  floorSlide("الدور الثاني: الجلدية والتجميل والليزر",
    [["f2_reception", "استقبال القسم"], ["f2_wait", "الانتظار"], ["f2_clinic", "عيادة جلدية"], ["f2_laser", "غرفة ليزر"]],
    "قسم عالي الهامش", ["3 غرف ليزر بأجهزة ليزر وتجميل", "عيادات جلدية مؤثثة", "قسم تعقيم واستقبال وانتظار مستقل"],
    "يلزم: فحص أجهزة الليزر وعقود صيانة");
  floorSlide("الدور الثالث: النساء والأطفال والباطنة",
    [["f3_wait", "منطقة الانتظار"], ["f3_clinic", "عيادة"], ["f3_clinic2", "عيادة"]],
    "مرحلة التشغيل الثانية", ["عيادات نساء وأطفال وباطنة وجراحة مؤثثة", "القسم الإداري للمجمع", "انتظار بإطلالة زجاجية على الشارع"],
    "يلزم: فحص الأجهزة المخزّنة");

  // L7 readiness
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "المجمع" });
  s.addText("الجاهزية: ما هو موجود وما يُستكمل", { placeholder: "title" });
  box(s, 5.6, 1.15, 3.9, 3.85, C.background2);
  T(s, "موجود ومجهّز", { x: 5.8, y: 1.3, w: 3.5, h: 0.45, size: 16, bold: true, color: C.accent1 });
  bullets(s, ["تشطيبات وأثاث كامل للأدوار الأربعة", "وحدات أسنان وأجهزة عيون وليزر", "صيدلية مجهزة بالكامل", "تكييف ومصعد وأنظمة إطفاء", "قيمة التجهيز ≈ 6.5 مليون (من المالك)"],
    { x: 5.8, y: 1.8, w: 3.5, h: 3.1, size: 12 });
  box(s, 2.55, 1.15, 2.9, 3.85, C.background1, { line: "D5E0E7" });
  T(s, "يُستكمل قبل الافتتاح", { x: 2.7, y: 1.3, w: 2.6, h: 0.45, size: 16, bold: true, color: C.accent5 });
  bullets(s, ["ترخيص وزارة الصحة وتجديد التراخيص", "شبكة IT وربط الأدوار ونظام HIS/نفيس", "تأهيل البانوراما وفحص الأجهزة", "معاينة المولد والغازات والنفايات"],
    { x: 2.7, y: 1.8, w: 2.6, h: 2.4, size: 12 });
  T(s, "تكلفة الاستكمال وما قبل الافتتاح ≈ 0.8 مليون، مشمولة في رأس المال", { x: 2.7, y: 4.25, w: 2.6, h: 0.7, size: 11, bold: true, color: C.text1 });
  photo(s, "f3_store", 0.45, 1.15, 1.95, 3.85, "أجهزة مخزّنة تحتاج فحص");

  // 2 Numbers
  sec("الفرصة");
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "الفرصة" });
  s.addText("الفرصة في أرقام (السيناريو الأساسي)", { placeholder: "title" });
  [["4.5 مليون", "رأس المال المطلوب على دفعتين"], [`${moic}x`, "مضاعف رأس المال خلال 7 سنوات"], [`≈ ${irr}%`, "معدل العائد الداخلي"], [D["سنة استرداد رأس المال"], "سنة استرداد رأس المال"]]
    .forEach(([v, l], i) => stat(s, 7.35 - i * 2.28, 1.2, 2.1, 1.5, String(v), l, { vsize: 28 }));
  box(s, 0.5, 3.0, 9, 1.95, C.background2);
  T(s, "الحصة الواحدة (500 ألف ريال)", { x: 5.2, y: 3.2, w: 4.1, h: 0.45, size: 18, bold: true });
  T(s, `يستلم صاحبها ≈ ${Math.round(D["عائد الحصة الواحدة خلال 7 سنوات (إجمالي المستلم)"] / 1000)} ألف ريال خلال 7 سنوات`, { x: 5.2, y: 3.7, w: 4.1, h: 0.9, size: 14, color: C.text2 });
  bullets(s, ["100% من النقد الموزع للمستثمرين حتى استرداد رأس المال كاملاً", "أتعاب المشغل مؤجلة بالكامل حتى الاسترداد", "الدفعة الثانية مشروطة بالترخيص والافتتاح"],
    { x: 0.7, y: 3.2, w: 4.3, h: 1.6, size: 13 });

  // 3 Why
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "الفرصة" });
  s.addText("لماذا هذا المجمع؟", { placeholder: "title" });
  [[ic.building, "أصل جاهز لا تموّله", "تجهيز بقيمة 6.5 مليون على 4 أدوار صرفه المالك؛ رأس مالك يذهب للتشغيل فقط"],
   [ic.map, "موقع تجاري رئيسي", "شارع الأمير سلطان بجوار مراكز تجارية، وصيدلية على الشارع مباشرة"],
   [ic.users, "سوق كبير ومتنامٍ", "جدة ≈ 3.75 مليون نسمة؛ ≈ 14 مليون مستفيد من التأمين الخاص في المملكة"],
   [ic.tie, "مشغّل متخصص", "مكين: خبرة في الجودة والاعتماد وإدارة المنشآت الصحية؛ أتعابها مرتبطة بنجاحك"],
  ].forEach(([im, h, b], i) => {
    const x = i % 2 ? 0.5 : 5.1, y = 1.2 + Math.floor(i / 2) * 1.85;
    box(s, x, y, 4.4, 1.65, C.background2);
    circleIcon(s, x + 3.55, y + 0.35, 0.7, im, C.accent1);
    T(s, h, { x: x + 0.2, y: y + 0.25, w: 3.2, h: 0.45, size: 16, bold: true });
    T(s, b, { x: x + 0.2, y: y + 0.75, w: 3.2, h: 0.85, size: 12, color: C.text2 });
  });

  // 4 Operating model
  sec("التشغيل والأرقام");
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "التشغيل والأرقام" });
  s.addText("التشغيل على ثلاث مراحل لتسريع التدفق النقدي", { placeholder: "title" });
  [["المرحلة 1 | مارس 2027", "صيدلية، رعاية عاجلة وطب عام، أسنان، جلدية وليزر، أشعة", "خدمات نقدية سريعة الدوران وعالية الهامش", H.teal],
   ["المرحلة 2 | سبتمبر 2027", "نساء وولادة، أطفال، عيون، باطنة", "تُفعّل مع اقتراب التعادل واكتمال عقود التأمين", H.deep],
   ["المرحلة 3 | 2028", "جراحة عامة (استشارات وعمليات صغرى)", "استكمال الطاقة والتحضير للاعتماد", H.navy]].forEach(([h, a, b, col], i) => {
    const x = 6.7 - i * 3.1;
    box(s, x, 1.2, 2.8, 3.0, col);
    T(s, h, { x: x + 0.15, y: 1.35, w: 2.5, h: 0.5, size: 15, bold: true, color: C.background1 });
    T(s, a, { x: x + 0.15, y: 1.95, w: 2.5, h: 1.2, size: 13, color: C.background1 });
    T(s, b, { x: x + 0.15, y: 3.2, w: 2.5, h: 0.9, size: 12, italic: true, color: C.accent4 });
  });
  T(s, "افتراضات محافظة: رفض مطالبات 12% (متوسط السوق المنشور 15–25%)، أسعار ضمن نطاقات سوق جدة، الليزر عند الحد الأدنى للسوق", { x: 0.5, y: 4.4, w: 9, h: 0.6, size: 12, color: C.text2 });

  // 5 Financials
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "التشغيل والأرقام" });
  s.addText(`إيراد ≈ ${Math.round(rev[3] / 1e6)} مليون وEBITDA ≈ ${M(eb[3])} مليون في 2030`, { placeholder: "title" });
  s.addChart(pres.charts.BAR, [
    { name: "صافي الإيراد", labels: YRS, values: rev.map((v) => +(v / 1e6).toFixed(1)) },
    { name: "EBITDA", labels: YRS, values: eb.map((v) => +(v / 1e6).toFixed(1)) },
  ], { x: 0.4, y: 1.1, w: 6.3, h: 3.9, barDir: "col", barGrouping: "clustered", chartColors: [H.teal, H.gold], showLegend: true, legendPos: "b",
    ...chartBase("مليون ريال"), dataLabelPosition: "outEnd", objectName: "growth_chart" });
  stat(s, 7.0, 1.2, 2.5, 1.15, `${M(D["أقصى احتياج تمويلي (ذروة العجز التراكمي)"])} م`, "أقصى احتياج تمويلي 2027", { vsize: 26 });
  stat(s, 7.0, 2.5, 2.5, 1.15, `${(D["هامش EBITDA 2030"] * 100).toFixed(0)}%`, "هامش EBITDA عند النضج", { vsize: 26 });
  stat(s, 7.0, 3.8, 2.5, 1.15, "2028", "أول سنة تشغيلية مربحة", { vsize: 26 });

  // 6 Structure
  sec("هيكل الاستثمار");
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "هيكل الاستثمار" });
  s.addText("دفعتان مرتبطتان بالإنجاز", { placeholder: "title" });
  [["الدفعة الأولى", "2.0 مليون", "يناير 2027", "عند توقيع اتفاقيات الإدارة والاستثمار وفتح الحساب المشترك", H.teal],
   ["الدفعة الثانية", "2.5 مليون", "أبريل 2027", "بشرط صدور الترخيص النهائي والافتتاح الفعلي وتحقيق مؤشرات أول شهرين", H.deep]].forEach(([h, v, d, c, col], i) => {
    const x = i ? 0.5 : 5.1;
    box(s, x, 1.2, 4.4, 2.3, col);
    T(s, h, { x: x + 0.2, y: 1.3, w: 4.0, h: 0.4, size: 16, bold: true, color: C.background1 });
    T(s, v, { x: x + 0.2, y: 1.7, w: 4.0, h: 0.7, size: 32, bold: true, color: C.background1 });
    T(s, d, { x: x + 0.2, y: 2.4, w: 4.0, h: 0.35, size: 14, bold: true, color: C.accent4 });
    T(s, c, { x: x + 0.2, y: 2.75, w: 4.0, h: 0.7, size: 12, color: C.background1 });
  });
  box(s, 0.5, 3.75, 9, 1.2, C.background2);
  T(s, "مستثمر واحد أو 2–3 مستثمرين بنفس الشروط", { x: 0.7, y: 3.85, w: 8.6, h: 0.4, size: 16, bold: true });
  T(s, "9 حصص × 500 ألف؛ كل مستثمر يستحق من التوزيعات بنسبة حصصه. مثال: 4 حصص (2 مليون) = 44.4% من حقوق المستثمرين", { x: 0.7, y: 4.25, w: 8.6, h: 0.6, size: 13, color: C.text2 });

  // 7 Waterfall
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "هيكل الاستثمار" });
  s.addText("أولوية الاسترداد لصالح المستثمرين", { placeholder: "title" });
  [["1", "المصروفات التشغيلية كاملة بما فيها الإيجار"], ["2", "حصة المالك من الإيراد، بسقف 50% من EBITDA مجتمعةً مع أتعاب مكين"],
   ["3", "الزكاة واحتياطي الصيانة واحتياطي سيولة 500 ألف"], ["4", "100% للمستثمرين حتى استرداد 4.5 مليون؛ أتعاب مكين تتراكم ولا تُصرف"],
   ["5", "سداد أتعاب مكين المؤجلة، ثم: 50% مستثمرون / 25% مكين / 25% مالك"]].forEach(([n, t], i) => {
    const y = 1.15 + i * 0.77;
    box(s, 0.5, y, 9, 0.62, i === 3 ? C.accent1 : i % 2 ? C.background1 : C.background2, { line: "D5E0E7" });
    s.addShape(pres.shapes.OVAL, { x: 8.85, y: y + 0.11, w: 0.4, h: 0.4, fill: { color: i === 3 ? H.gold : H.teal }, line: { type: "none" }, objectName: `wf${i}` });
    T(s, n, { x: 8.85, y: y + 0.11, w: 0.4, h: 0.4, size: 13, bold: true, color: C.background1, align: "center", valign: "middle", margin: 0 });
    T(s, t, { x: 0.7, y: y + 0.06, w: 8.0, h: 0.5, size: 14, valign: "middle", color: i === 3 ? C.background1 : C.text1, bold: i === 3 });
  });

  // 8 Investor cash flows
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "هيكل الاستثمار" });
  s.addText("التدفقات النقدية للمستثمرين", { placeholder: "title" });
  s.addChart([
    { type: pres.charts.BAR, data: [{ name: "التدفق السنوي", labels: YRS, values: inv.map((v) => +(v / 1e6).toFixed(2)) }], options: { chartColors: [H.teal], barDir: "col" } },
    { type: pres.charts.LINE, data: [{ name: "التراكمي", labels: YRS, values: invCum.map((v) => +(v / 1e6).toFixed(2)) }], options: { chartColors: [H.gold], lineSize: 2, lineDataSymbol: "circle", lineDataSymbolSize: 6, showValue: false } },
  ], { x: 0.4, y: 1.1, w: 5.9, h: 3.9, showLegend: true, legendPos: "b", ...chartBase("مليون ريال"), dataLabelFormatCode: "0.0", objectName: "investor_chart" });
  table(s, [
    ["السنة", "لكل حصة (ألف)"],
    ...YRS.map((y, i) => { const v = Math.round(inv[i] / 9 / 1000); return [y, v < 0 ? `(${-v})` : v.toLocaleString("en-US")]; }),
    ["الإجمالي المستلم", Math.round(D["عائد الحصة الواحدة خلال 7 سنوات (إجمالي المستلم)"] / 1000).toLocaleString("en-US")],
  ], { x: 6.6, y: 1.15, colW: [1.6, 1.3], size: 12, rowH: 0.36, alignAll: "center", hiRows: [8], boldRows: [8] });
  T(s, "2033 يشمل تحصيل ذمم التأمين المتبقية والاحتياطي عند نهاية العقد", { x: 6.4, y: 4.55, w: 3.1, h: 0.5, size: 10, color: C.text2 });

  // 9 Scenarios
  sec("المخاطر والحماية");
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "المخاطر والحماية" });
  s.addText("اختبار الحساسية: أربعة سيناريوهات", { placeholder: "title" });
  const g = (k, f) => "1234".split("").map((x) => f(SN[x][k]));
  table(s, [
    ["المؤشر", "أساسي", "تأخير ترخيص", "متحفظ", "متفائل"],
    ["أيام التجهيز / الطلب", "60 / 100%", "120 / 100%", "120 / 80%", "60 / 115%"],
    ["أقصى احتياج تمويلي (مليون)", ...g("أقصى احتياج تمويلي (ذروة العجز التراكمي)", (v) => M(v))],
    ["EBITDA 2030 (مليون)", ...g("EBITDA 2030", (v) => M(v))],
    ["معدل العائد الداخلي", ...g("معدل العائد الداخلي IRR", (v) => v < 0 ? `(${(-v * 100).toFixed(0)}%)` : `${(v * 100).toFixed(0)}%`)],
    ["مضاعف رأس المال", ...g("مضاعف رأس المال (MOIC)", (v) => `${v.toFixed(2)}x`)],
    ["سنة الاسترداد", ...g("سنة استرداد رأس المال", (v) => String(v))],
  ], { x: 0.5, y: 1.15, colW: [2.8, 1.55, 1.55, 1.55, 1.55], size: 12, rowH: 0.4, hiRows: [4, 5] });
  box(s, 0.5, 4.15, 9, 0.8, C.background2);
  T(s, "تأخير الترخيص لا يغيّر جدوى المشروع. الخطر الحقيقي هو ضعف الطلب، ولذلك فإن التسويق وعقود التأمين المبكرة والأطباء ذوي قاعدة المرضى أولويات الإدارة الأولى", { x: 0.7, y: 4.2, w: 8.6, h: 0.7, size: 12, color: C.text2, valign: "middle" });

  // 10 Risks
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "المخاطر والحماية" });
  s.addText("المخاطر الرئيسية وكيف نديرها", { placeholder: "title" });
  table(s, [
    ["الخطر", "الأثر", "الضابط"],
    ["تأخر الترخيص", "عالٍ", "مسؤول ترخيص متفرغ؛ الدفعة الثانية لا تُضخ قبل الترخيص"],
    ["بطء نمو المرضى", "عالٍ", "حملة إطلاق، أطباء بقاعدة مرضى، تتبع أسبوعي للحجوزات"],
    ["رفض مطالبات التأمين", "متوسط", "فريق RCM، تدقيق قبل الرفع، ربط نفيس من اليوم الأول"],
    ["اشتراطات التوطين", "متوسط", "أطباء أسنان وفنيو أشعة ومختبر سعوديون من البداية"],
    ["حالة الأجهزة الموروثة", "متوسط", "فحص هندسي طبي شامل وعقود صيانة واحتياطي 1.5%"],
  ], { x: 0.5, y: 1.15, colW: [2.4, 1.1, 5.5], size: 13, rowH: 0.6 });

  // 11 Governance
  s = pres.addSlide({ masterName: "CONTENT", sectionTitle: "المخاطر والحماية" });
  s.addText("الحوكمة وحماية المستثمرين", { placeholder: "title" });
  [[ic.bank, "حساب بتوقيع مزدوج", "مكين + ممثل المستثمرين؛ لا صرف دون توقيعين"],
   [ic.file, "تقارير ومراجعة مستقلة", "قوائم شهرية ولوحة مؤشرات وحق تعيين مراجع حسابات"],
   [ic.users, "لجنة إشراف ربع سنوية", "المالك والمستثمرون ومكين"],
   [ic.chart, "مواءمة المصالح", "أتعاب مكين مؤجلة حتى الاسترداد؛ سقف 50% من EBITDA لحصة المالك والأتعاب"],
  ].forEach(([im, h, b], i) => {
    const x = i % 2 ? 0.5 : 5.1, y = 1.2 + Math.floor(i / 2) * 1.85;
    box(s, x, y, 4.4, 1.65, C.background2);
    circleIcon(s, x + 3.55, y + 0.35, 0.7, im, C.accent1);
    T(s, h, { x: x + 0.2, y: y + 0.25, w: 3.2, h: 0.45, size: 16, bold: true });
    T(s, b, { x: x + 0.2, y: y + 0.75, w: 3.2, h: 0.85, size: 12, color: C.text2 });
  });

  // 12 Next steps
  sec("الخطوات التالية");
  s = pres.addSlide({ masterName: "DARK", sectionTitle: "الخطوات التالية" });
  s.addText("الخطوات التالية", { placeholder: "title" });
  s.addText([
    { text: "تأكيد الاهتمام وعدد الحصص المطلوبة", options: { bullet: { type: "number" }, breakLine: true } },
    { text: "الاطلاع على دراسة الجدوى والنموذج المالي التفصيلي", options: { bullet: { type: "number" }, breakLine: true } },
    { text: "مراجعة اتفاقية الاستثمار مع المستشار القانوني", options: { bullet: { type: "number" }, breakLine: true } },
    { text: "التوقيع وضخ الدفعة الأولى في يناير 2027", options: { bullet: { type: "number" } } },
  ], { placeholder: "body", paraSpaceAfter: 6 });

  await finish(pres, process.argv[2]);
})();
