import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.comments import Comment

OUT = sys.argv[1]
SEL = int(sys.argv[2]) if len(sys.argv) > 2 else 1
OPM = int(sys.argv[3]) if len(sys.argv) > 3 else 2
CAP = int(sys.argv[4]) if len(sys.argv) > 4 else 2000000

wb = Workbook()
F = "Arial"
BLUE = Font(name=F, color="0000FF")
BLK = Font(name=F)
BOLD = Font(name=F, bold=True)
GRN = Font(name=F, color="008000")
TITLE = Font(name=F, bold=True, size=14, color="FFFFFF")
HDR = Font(name=F, bold=True, color="FFFFFF")
NAVY = PatternFill("solid", fgColor="1F3864")
TEAL = PatternFill("solid", fgColor="2E75B6")
LIGHT = PatternFill("solid", fgColor="DDEBF7")
YEL = PatternFill("solid", fgColor="FFFF00")
GREY = PatternFill("solid", fgColor="F2F2F2")
thin = Side(style="thin", color="BFBFBF")
BOX = Border(top=thin, bottom=thin, left=thin, right=thin)
NUM = '#,##0;(#,##0);"-"'
PCT = '0.0%;(0.0%);"-"'
MULT = '0.00"x"'

A = "'الافتراضات'!"
M = "'موازنة 2027'!"
P = "'توقعات 7 سنوات'!"

def sheet(name):
    ws = wb.create_sheet(name)
    ws.sheet_view.rightToLeft = True
    ws.sheet_view.showGridLines = False
    return ws

def title(ws, text, sub=None, width=16):
    ws.merge_cells(start_row=1, start_column=2, end_row=1, end_column=width)
    c = ws.cell(1, 2, text); c.font = TITLE; c.fill = NAVY
    c.alignment = Alignment(horizontal="right", vertical="center")
    ws.row_dimensions[1].height = 28
    if sub:
        ws.cell(2, 2, sub).font = Font(name=F, italic=True, color="595959")

def section(ws, r, text, c1=2, c2=12):
    for c in range(c1, c2 + 1):
        ws.cell(r, c).fill = TEAL
    x = ws.cell(r, c1, text); x.font = HDR

def put(ws, r, c, v, font=BLK, fmt=None, fill=None, bold=False, note=None):
    x = ws.cell(r, c, v)
    x.font = Font(name=F, bold=bold, color=font.color) if bold else font
    if fmt: x.number_format = fmt
    if fill: x.fill = fill
    if note: x.comment = Comment(note, "Makeen")
    return x

# =====================================================================
# 1) ASSUMPTIONS
# =====================================================================
wa = wb.active; wa.title = "الافتراضات"
wa.sheet_view.rightToLeft = True; wa.sheet_view.showGridLines = False
title(wa, "مجمع تشافي الطبي – جدة | الافتراضات والمدخلات", "الخلايا بالأزرق = مدخلات قابلة للتعديل | الخلفية الصفراء = افتراضات رئيسية تحتاج تأكيد | الأسود = معادلات | جميع المبالغ بالريال السعودي", 13)
for col, w in zip("ABCDEFGHIJKLMNO", [2, 44, 14, 12, 14, 14, 13, 13, 14, 16, 14, 13, 13, 13, 13]):
    wa.column_dimensions[col].width = w

N = {}  # named cell addresses
r = 4
section(wa, r, "1) السيناريو النشط والإعدادات العامة", 2, 13); r += 1
put(wa, r, 2, "السيناريو النشط (1 أساسي | 2 تأخير ترخيص | 3 متحفظ | 4 متفائل)", bold=True)
put(wa, r, 3, SEL, BLUE, fill=YEL, note="غيّر الرقم لتغيير السيناريو على كامل النموذج"); N["sel"] = f"$C${r}"; r += 1
put(wa, r, 2, "نموذج تعاقد الأطباء (1 رواتب ثابتة + عمولة | 2 شراكة أطباء: نسبة عالية + أساسي رمزي)", bold=True)
put(wa, r, 3, OPM, BLUE, fill=YEL, note="النموذج 2: راتب أساسي منخفض + نسبة أعلى من إيراد الطبيب؛ شائع في الأسنان والجلدية والتجميل بجدة"); N["opm"] = f"$C${r}"; r += 2

put(wa, r, 2, "مُعامل السيناريو", bold=True)
for i, h in enumerate(["1 أساسي", "2 تأخير", "3 متحفظ", "4 متفائل", "النشط"]):
    put(wa, r, 3 + i, h, bold=True, fill=LIGHT)
r += 1
put(wa, r, 2, "أشهر ما قبل الافتتاح (تجهيز وترخيص)")
for i, v in enumerate([2, 4, 4, 2]): put(wa, r, 3 + i, v, BLUE, '0')
put(wa, r, 7, f"=INDEX(C{r}:F{r},{N['sel']})", fmt='0', fill=GREY); N["pre"] = f"$G${r}"; r += 1
put(wa, r, 2, "مُعامل حجم الطلب (نسبة من الأساسي)")
for i, v in enumerate([1.0, 1.0, 0.8, 1.15]): put(wa, r, 3 + i, v, BLUE, '0%')
put(wa, r, 7, f"=INDEX(C{r}:F{r},{N['sel']})", fmt='0%', fill=GREY); N["vol"] = f"$G${r}"; r += 2

gen = [
    ("days", "أيام العمل الشهرية للعيادات", 26, '0', "مجمع يعمل 6 أيام/أسبوع بفترتين"),
    ("ins", "نسبة مرضى التأمين من الإيراد (عيادات + وصفات)", 0.60, '0%', "تقدير سوق جدة لمجمعات الشريحة المتوسطة-العليا"),
    ("rej", "نسبة الخصومات والرفض التأميني", 0.12, '0.0%', "متوسط السوق السعودي 15–25% (تقديرات منشورة)؛ افترضنا 12% مع إدارة RCM مركزية وتدقيق قبل الرفع"),
    ("lag", "مدة تحصيل التأمين (أشهر)", 2, '0', "متوسط 60 يوماً بعد الرفع عبر نفيس"),
    ("ins0", "نسبة التأمين في الأشهر الأولى (قبل اكتمال عقود شركات التأمين)", 0.30, '0%', "منشأة جديدة تحتاج 3–6 أشهر لدخول شبكات شركات التأمين"),
    ("insm", "عدد أشهر التشغيل بنسبة التأمين المنخفضة", 6, '0', None),
    ("pos", "رسوم نقاط البيع والبنوك على الكاش", 0.015, '0.0%', None),
    ("oh", "تكاليف إضافية على الرواتب (تأمينات، تأمين طبي، إقامات، نهاية خدمة)", 0.18, '0%', None),
    ("pg", "نمو الأسعار السنوي (من 2029)", 0.03, '0.0%', None),
    ("cg", "تضخم التكاليف السنوي (من 2028)", 0.03, '0.0%', None),
    ("rent", "الإيجار السنوي (يدفعه التشغيل من أول يوم)", 1000000, NUM, "من المالك: مليون ريال سنوياً، المتبقي 7 سنوات"),
    ("resc", "الزيادة السنوية في الإيجار", 0.0, '0.0%', "افتراض: ثابت – يحتاج تأكيد من عقد الإيجار"),
    ("zak", "الزكاة (تقريبية على الربح الموجب)", 0.025, '0.0%', "تقدير مبسط؛ الوعاء الزكوي الفعلي يحدده المحاسب"),
    ("mres", "احتياطي صيانة واستبدال أجهزة (% من الإيراد، من 2028)", 0.015, '0.0%', None),
    ("cap", "إجمالي رأس مال المستثمرين", CAP, NUM, "4.5 مليون على دفعتين – يمكن توزيعها على 2–3 مستثمرين بنفس الشروط"),
    ("tr1", "الدفعة الأولى من المستثمرين (عند التوقيع)", 2000000, NUM, "تغطي التجهيز وأول 4–5 أشهر تشغيل"),
    ("tr2m", "شهر ضخ الدفعة الثانية", 4, '0', "مشروطة بصدور الترخيص النهائي والافتتاح الفعلي وتحقيق مؤشرات أول شهرين"),
    ("unit", "قيمة الحصة الاستثمارية الواحدة", 500000, NUM, "يسمح بدخول 2–3 مستثمرين أو أكثر بنفس الشروط، كلٌ حسب عدد حصصه"),
    ("minc", "حد أدنى للنقد التشغيلي قبل التوزيع", 500000, NUM, "احتياطي سيولة يبقى في الشركة"),
    ("launch", "تسويق إطلاق إضافي شهرياً (أول 3 أشهر تشغيل)", 30000, NUM, None),
    ("ph2", "شهر تشغيل بدء المرحلة الثانية (نساء، أطفال، عيون، باطنة)", 7, '0', "المرحلة 1: صيدلية + رعاية عاجلة + أسنان + جلدية وليزر (خدمات نقدية عالية الهامش). المرحلة 2 عند اقتراب التعادل"),
]
for key, lab, v, fmt, note in gen:
    put(wa, r, 2, lab)
    put(wa, r, 3, v, BLUE, fmt, fill=YEL if key in ("ins", "rent", "cap", "rej") else None, note=note)
    N[key] = f"$C${r}"; r += 1
r += 1

section(wa, r, "2) منحنى نمو الطلب – نسبة الوصول للطاقة الناضجة حسب شهر التشغيل", 2, 13); r += 1
put(wa, r, 2, "شهر التشغيل", bold=True)
for i in range(12): put(wa, r, 3 + i, i + 1, bold=True, fill=LIGHT, fmt='0')
r += 1
put(wa, r, 2, "% من الطاقة الناضجة", note=None)
ramp = [0.20, 0.30, 0.38, 0.45, 0.52, 0.58, 0.63, 0.67, 0.71, 0.74, 0.77, 0.80]
for i, v in enumerate(ramp): put(wa, r, 3 + i, v, BLUE, '0%')
N["ramp"] = f"$C${r}:$N${r}"
wa.cell(r, 2).comment = Comment("مجمع جديد بلا قاعدة مرضى: يبدأ 20% ويصل 80% بنهاية السنة الأولى. الصيدلية والجلدية عادة أسرع.", "Makeen")
r += 2

section(wa, r, "3) الأقسام الطبية – محركات الإيراد (عند النضج 100%)", 2, 13); r += 1
hd = ["القسم", "شهر بدء التشغيل", "عدد مقدمي الخدمة", "مرضى/يوم لكل مقدم", "متوسط الفاتورة", "مستهلكات %", "العمولة النشطة %", "الراتب النشط/شهر", "إيراد شهري ناضج", "مرضى/يوم ناضج", "نموذج1: عمولة", "نموذج1: راتب", "نموذج2: عمولة", "نموذج2: أساسي"]
for i, h in enumerate(hd):
    x = put(wa, r, 2 + i, h, bold=True, fill=LIGHT); x.alignment = Alignment(wrap_text=True, horizontal="center")
wa.row_dimensions[r].height = 32
r += 1
depts = [
    ("طب عام ورعاية عاجلة (الأرضي)", 1, 2, 16, 220, 0.08, 0.10, 14000, 0.10, 14000),
    ("أسنان (كرسيان)", 1, 2, 8, 500, 0.14, 0.12, 18000, 0.40, 3000),
    ("أسنان – الكرسي الثالث", 5, 1, 8, 500, 0.14, 0.12, 18000, 0.40, 3000),
    ("جلدية (استشاري/أخصائي)", 1, 1, 16, 450, 0.15, 0.12, 30000, 0.40, 5000),
    ("ليزر وتجميل (أخصائيات – 3 غرف)", 1, 2, 8, 350, 0.10, 0.05, 8000, 0.10, 7000),
    ("نساء وولادة", "ph2", 1, 16, 350, 0.08, 0.12, 32000, 0.40, 5000),
    ("أطفال", "ph2", 1, 18, 220, 0.06, 0.10, 25000, 0.35, 5000),
    ("عيون", "ph2", 1, 14, 320, 0.06, 0.12, 28000, 0.40, 5000),
    ("باطنة", "ph2", 1, 14, 280, 0.06, 0.10, 25000, 0.35, 5000),
    ("أشعة عامة + بانوراما أسنان (فني)", 2, 1, 8, 180, 0.05, 0.0, 9000, 0.0, 9000),
    ("جراحة عامة (استشارات وعمليات صغرى)", 13, 1, 10, 400, 0.10, 0.12, 28000, 0.40, 5000),
]
d0 = r
for name, st, pr, vi, tk, cons, com, sal, com2, sal2 in depts:
    put(wa, r, 2, name)
    put(wa, r, 3, f"={N['ph2']}" if st == "ph2" else st, GRN if st == "ph2" else BLUE, '0')
    for j, (v, fm) in enumerate([(pr, '0'), (vi, '0'), (tk, NUM), (cons, '0%')]):
        put(wa, r, 4 + j, v, BLUE, fm)
    for j, (v, fm) in enumerate([(com, '0%'), (sal, NUM), (com2, '0%'), (sal2, NUM)]):
        put(wa, r, 12 + j, v, BLUE, fm)
    put(wa, r, 8, f"=CHOOSE({N['opm']},L{r},N{r})", fmt='0%')
    put(wa, r, 9, f"=CHOOSE({N['opm']},M{r},O{r})", fmt=NUM)
    put(wa, r, 10, f"=D{r}*E{r}*F{r}*{N['days']}", fmt=NUM)
    put(wa, r, 11, f"=D{r}*E{r}", fmt='0')
    r += 1
d1 = r - 1
put(wa, r, 2, "الإجمالي", bold=True)
put(wa, r, 4, f"=SUM(D{d0}:D{d1})", fmt='0', bold=True)
put(wa, r, 10, f"=SUM(J{d0}:J{d1})", fmt=NUM, bold=True); N["clin_m"] = f"$J${r}"
put(wa, r, 11, f"=SUM(K{d0}:K{d1})", fmt='0', bold=True); N["vis_m"] = f"$K${r}"
r += 1
put(wa, r, 2, "ملاحظة: الأسعار ومعدلات المرضى تقديرات لسوق جدة (حي السلامة/شارع الأمير سلطان) ويجب التحقق منها بمسح أسعار المنافسين القريبين وعقود التأمين الفعلية.", Font(name=F, italic=True, color="7F7F7F"))
r += 2
N["d0"], N["d1"] = d0, d1

section(wa, r, "4) الصيدلية (على الشارع – الدور الأرضي)", 2, 13); r += 1
ph = [
    ("cap_rx", "نسبة الوصفات المصروفة من صيدلية المجمع", 0.50, '0%', None),
    ("rxv", "متوسط قيمة الوصفة", 100, NUM, None),
    ("walk", "مبيعات الزبائن من الشارع يومياً عند النضج", 2000, NUM, "واجهة مباشرة على الأمير سلطان بجوار سلطان مول وإكسترا"),
    ("phd", "أيام عمل الصيدلية شهرياً", 30, '0', None),
    ("cogs", "تكلفة البضاعة المباعة %", 0.75, '0%', "هامش صيدلية مجتمعية نموذجي 22–28%"),
]
for key, lab, v, fmt, note in ph:
    put(wa, r, 2, lab); put(wa, r, 3, v, BLUE, fmt, note=note); N[key] = f"$C${r}"; r += 1
put(wa, r, 2, "إيراد الصيدلية الشهري الناضج (معادلة)", bold=True)
put(wa, r, 3, f"={N['vis_m']}*{N['days']}*{N['cap_rx']}*{N['rxv']}+{N['walk']}*{N['phd']}", fmt=NUM, bold=True); N["ph_m"] = f"$C${r}"
r += 2

section(wa, r, "5) الكادر غير الطبي والتمريضي والإداري", 2, 13); r += 1
for i, h in enumerate(["الوظيفة", "العدد", "الراتب الشهري", "يبدأ من (1 التعاقد | 2 الافتتاح | 3 المرحلة 2)", "تكلفة شهرية كاملة"]):
    x = put(wa, r, 2 + i, h, bold=True, fill=LIGHT); x.alignment = Alignment(wrap_text=True, horizontal="center")
wa.row_dimensions[r].height = 32
r += 1
staff = [
    ("مدير المجمع (تنفيذي)", 1, 20000, 1), ("بدل مدير طبي", 1, 5000, 2), ("مسؤول ترخيص وجودة", 1, 9000, 1),
    ("محاسب", 1, 9000, 1), ("أخصائي تقنية معلومات", 1, 8000, 1), ("مسوق رقمي وعلاقات", 1, 8000, 1),
    ("منسق تأمين ومطالبات (RCM)", 1, 7000, 2), ("منسق تأمين – المرحلة 2", 1, 7000, 3), ("استقبال وخدمة عملاء", 3, 5500, 2), ("استقبال – المرحلة 2", 1, 5500, 3), ("كاشير", 1, 5000, 2),
    ("تمريض", 4, 6500, 2), ("تمريض – المرحلة 2", 3, 6500, 3), ("مساعد طبيب أسنان", 2, 5000, 2),
    ("صيدلي", 2, 12000, 2), ("مساعد صيدلي", 1, 5000, 2), ("فني مختبر وسحب عينات", 1, 6500, 3),
    ("نظافة وخدمات (تعهيد)", 4, 2800, 2), ("أمن (تعهيد)", 2, 3200, 2),
]
s0 = r
for nm, cnt, sal, st in staff:
    put(wa, r, 2, nm); put(wa, r, 3, cnt, BLUE, '0'); put(wa, r, 4, sal, BLUE, NUM); put(wa, r, 5, st, BLUE, '0')
    put(wa, r, 6, f"=C{r}*D{r}*(1+{N['oh']})", fmt=NUM); r += 1
s1 = r - 1
put(wa, r, 2, "الإجمالي", bold=True); put(wa, r, 3, f"=SUM(C{s0}:C{s1})", fmt='0', bold=True)
put(wa, r, 6, f"=SUM(F{s0}:F{s1})", fmt=NUM, bold=True); N["staff_m"] = f"$F${r}"
N["s0"], N["s1"] = s0, s1
r += 1
put(wa, r, 2, "ملاحظة: نسب السعودة المطلوبة للمجمعات الطبية تُراعى في الاستقبال والإدارة والصيدلة؛ الرواتب تقديرية.", Font(name=F, italic=True, color="7F7F7F"))
r += 2

section(wa, r, "6) المصروفات التشغيلية الثابتة الشهرية", 2, 13); r += 1
for i, h in enumerate(["البند", "شهرياً", "يبدأ من (1 التعاقد | 2 الافتتاح)"]):
    put(wa, r, 2 + i, h, bold=True, fill=LIGHT)
r += 1
fx = [
    ("الإيجار", f"={N['rent']}/12", 1), ("كهرباء ومياه", 12000, 1), ("نظام HIS/EMR وربط نفيس (اشتراك)", 8000, 2),
    ("إنترنت واتصالات", 3000, 1), ("عقود صيانة (أجهزة طبية، تكييف، حريق، مصاعد)", 12000, 2),
    ("نفايات طبية وتعقيم", 3000, 2), ("تأمين أخطاء مهنية وممتلكات", 4000, 2), ("مستلزمات مكتبية وضيافة", 3000, 1),
    ("تسويق تشغيلي مستمر", 25000, 2), ("محاسبة خارجية واستشارات قانونية", 4000, 1), ("رسوم حكومية واشتراكات متجددة", 3000, 1),
]
f0 = r
for nm, v, st in fx:
    put(wa, r, 2, nm); put(wa, r, 3, v, GRN if isinstance(v, str) else BLUE, NUM); put(wa, r, 4, st, BLUE, '0'); r += 1
f1 = r - 1
put(wa, r, 2, "الإجمالي (شامل الإيجار)", bold=True); put(wa, r, 3, f"=SUM(C{f0}:C{f1})", fmt=NUM, bold=True); N["fx_m"] = f"$C${r}"
N["f0"], N["f1"] = f0, f1
r += 2

section(wa, r, "7) تكاليف ما قبل الافتتاح (مرة واحدة)", 2, 13); r += 1
for i, h in enumerate(["البند", "المبلغ", "شهر الصرف"]):
    put(wa, r, 2 + i, h, bold=True, fill=LIGHT)
r += 1
po = [
    ("تجديد/استخراج التراخيص (صحة، بلدي، سلامة، إشعاعي، تصنيف)", 60000, 1, "جميع التراخيص الظاهرة منتهية منذ 2025؛ ترخيص المجمع من وزارة الصحة غير موجود"),
    ("إصلاحات وتشطيبات (أرضيات مفتوحة، دهانات، ترميمات)", 70000, 1, "ملاحظات من فيديوهات المعاينة"),
    ("تأهيل الأشعة وجهاز البانوراما (خارج الخدمة) ومسح إشعاعي", 60000, 1, None),
    ("بنية الشبكة والربط بين الأدوار وأجهزة الحاسب", 100000, 1, "غرف IT غير مكتملة ولا ربط بين الأدوار"),
    ("إعداد نظام HIS/EMR والربط مع نفيس وشركات التأمين", 50000, 1, None),
    ("هوية وإطلاق وتسويق ما قبل الافتتاح", 60000, "pre", None),
    ("مخزون أولي للصيدلية (جزء بالآجل من الموزعين)", 150000, "pre", "افتراض: الموزعون يمنحون آجل 60–90 يوماً لجزء من المخزون"),
    ("مستلزمات طبية واستهلاكية أولية", 80000, "pre", None),
    ("توظيف واستقدام وتصنيف الكوادر", 90000, 1, None),
]
p0 = r
for nm, v, mo, note in po:
    put(wa, r, 2, nm, note=note); put(wa, r, 3, v, BLUE, NUM)
    put(wa, r, 4, f"={N['pre']}" if mo == "pre" else mo, GRN if mo == "pre" else BLUE, '0'); r += 1
put(wa, r, 2, "احتياطي طوارئ 10%"); put(wa, r, 3, f"=SUM(C{p0}:C{r-1})*0.1", fmt=NUM); put(wa, r, 4, 1, BLUE, '0'); r += 1
p1 = r - 1
put(wa, r, 2, "الإجمالي", bold=True); put(wa, r, 3, f"=SUM(C{p0}:C{p1})", fmt=NUM, bold=True); N["po_tot"] = f"$C${r}"
N["p0"], N["p1"] = p0, p1
r += 2

section(wa, r, "8) هيكل الصفقة المقترح (قابل للتفاوض)", 2, 13); r += 1
years = list(range(2027, 2034))
put(wa, r, 2, "السنة", bold=True)
for i, y in enumerate(years): put(wa, r, 3 + i, str(y), bold=True, fill=LIGHT)
r += 1
put(wa, r, 2, "نسبة المالك من صافي الإيراد", note="تدفع شهرياً من أول شهر تشغيل – أولوية قبل الأرباح")
for i, v in enumerate([0.0, 0.03, 0.04, 0.05, 0.05, 0.05, 0.05]): put(wa, r, 3 + i, v, BLUE, '0.0%', fill=YEL)
N["own_r"] = r; r += 1
put(wa, r, 2, "أتعاب إدارة مكين من صافي الإيراد")
for i, v in enumerate([0.0, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03]): put(wa, r, 3 + i, v, BLUE, '0.0%', fill=YEL)
wa.cell(r, 3).comment = Comment("تُستحق الأتعاب سنوياً لكنها لا تُدفع إطلاقاً قبل استرداد المستثمرين كامل رأس مالهم؛ تتراكم كرصيد مؤجل يُسدد بعد الاسترداد وقبل توزيعات المرحلة 2", "Makeen")
N["mk_r"] = r; r += 2
put(wa, r, 2, "سقف حماية المستثمر: حصة المالك + أتعاب مكين لا تتجاوز % من EBITDA السنوي"); put(wa, r, 3, 0.50, BLUE, '0%', fill=YEL, note="في السنوات الضعيفة تنخفض الحصص تلقائياً بدل أن تأكل رأس مال المستثمر"); N["fcap"] = f"$C${r}"; r += 2
put(wa, r, 2, "المرحلة 1 – حتى استرداد رأس مال المستثمر", bold=True); r += 1
put(wa, r, 2, "حصة المستثمر من النقد القابل للتوزيع"); put(wa, r, 3, 1.00, BLUE, '0%', fill=YEL); N["t1i"] = f"$C${r}"; r += 1
put(wa, r, 2, "حصة مكين"); put(wa, r, 3, f"=1-{N['t1i']}", fmt='0%'); r += 1
put(wa, r, 2, "المرحلة 2 – بعد الاسترداد", bold=True); r += 1
put(wa, r, 2, "حصة المستثمر"); put(wa, r, 3, 0.50, BLUE, '0%', fill=YEL); N["t2i"] = f"$C${r}"; r += 1
put(wa, r, 2, "حصة مكين"); put(wa, r, 3, 0.25, BLUE, '0%', fill=YEL); N["t2m"] = f"$C${r}"; r += 1
put(wa, r, 2, "حصة المالك"); put(wa, r, 3, f"=1-{N['t2i']}-{N['t2m']}", fmt='0%'); N["t2o"] = f"$C${r}"; r += 1
put(wa, r, 2, "استثمار المالك السابق (تجهيز)"); put(wa, r, 3, 6500000, BLUE, NUM, note="من المالك"); N["own_inv"] = f"$C${r}"; r += 1
put(wa, r, 2, "عرض المالك في الإعلان: حصته من صافي الدخل"); put(wa, r, 3, 0.40, BLUE, '0%', note="الإعلان: 60% مشغل / 40% مالك من صافي الدخل"); N["own_ad"] = f"$C${r}"; r += 1

# =====================================================================
# 2) MONTHLY BUDGET 2027
# =====================================================================
wm = sheet("موازنة 2027")
title(wm, "الموازنة التشغيلية الشهرية 2027 – قائمة الدخل والتدفق النقدي", "تبدأ من تاريخ التعاقد (يناير 2027) | جميع المبالغ بالريال", 15)
wm.column_dimensions["A"].width = 2; wm.column_dimensions["B"].width = 46
for c in range(3, 16): wm.column_dimensions[L(c)].width = 12.5
months = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]
MC = [L(c) for c in range(3, 15)]  # C..N
r = 4
put(wm, r, 2, "البند", bold=True, fill=LIGHT)
for i, mname in enumerate(months): put(wm, r, 3 + i, mname, bold=True, fill=LIGHT)
put(wm, r, 15, "إجمالي 2027", bold=True, fill=LIGHT)
r += 1
put(wm, r, 2, "رقم الشهر"); [put(wm, r, 3 + i, i + 1, fmt='0') for i in range(12)]; RM = r; r += 1
put(wm, r, 2, "شهر التشغيل (0 = تجهيز)")
for i, c in enumerate(MC): put(wm, r, 3 + i, f"=MAX(0,{c}{RM}-{A}{N['pre']})", fmt='0')
RI = r; r += 1
put(wm, r, 2, "الحالة")
for c in MC: put(wm, r, MC.index(c) + 3, f'=IF({c}{RI}=0,"تجهيز","تشغيل")')
r += 2

def rowsum(ws, rr):
    put(ws, rr, 15, f"=SUM(C{rr}:N{rr})", fmt=NUM, bold=True)

section(wm, r, "عدد المرضى (زيارات شهرية)", 2, 15); r += 1
vis_rows = {}
for k, dr in enumerate(range(N["d0"], N["d1"] + 1)):
    put(wm, r, 2, f"={A}B{dr}", GRN)
    for c in MC:
        kk = f"({c}${RI}-{A}$C${dr}+1)"
        put(wm, r, MC.index(c) + 3,
            f"=IF(AND({c}${RI}>0,{kk}>=1),{A}$D${dr}*{A}$E${dr}*{A}{N['days']}*INDEX({A}{N['ramp']},MIN(12,{kk}))*{A}{N['vol']},0)", fmt=NUM)
    rowsum(wm, r); vis_rows[dr] = r; r += 1
put(wm, r, 2, "إجمالي الزيارات", bold=True)
v0, v1 = vis_rows[N["d0"]], vis_rows[N["d1"]]
for c in MC: put(wm, r, MC.index(c) + 3, f"=SUM({c}{v0}:{c}{v1})", fmt=NUM, bold=True)
rowsum(wm, r); RVT = r; r += 2

put(wm, r, 2, "نسبة مرضى التأمين النشطة")
for c in MC: put(wm, r, MC.index(c) + 3, f"=IF({c}{RI}<={A}{N['insm']},{A}{N['ins0']},{A}{N['ins']})", fmt='0%')
RIM = r; r += 2
section(wm, r, "الإيرادات", 2, 15); r += 1
rev_rows = {}
for dr in range(N["d0"], N["d1"] + 1):
    put(wm, r, 2, f"={A}B{dr}", GRN)
    for c in MC: put(wm, r, MC.index(c) + 3, f"={c}{vis_rows[dr]}*{A}$F${dr}", fmt=NUM)
    rowsum(wm, r); rev_rows[dr] = r; r += 1
r0c, r1c = rev_rows[N["d0"]], rev_rows[N["d1"]]
put(wm, r, 2, "إيراد العيادات الإجمالي", bold=True)
for c in MC: put(wm, r, MC.index(c) + 3, f"=SUM({c}{r0c}:{c}{r1c})", fmt=NUM, bold=True)
rowsum(wm, r); RCL = r; r += 1
put(wm, r, 2, "صيدلية – وصفات المجمع")
for c in MC: put(wm, r, MC.index(c) + 3, f"={c}{RVT}*{A}{N['cap_rx']}*{A}{N['rxv']}", fmt=NUM)
rowsum(wm, r); RRX = r; r += 1
put(wm, r, 2, "صيدلية – مبيعات الشارع")
for c in MC: put(wm, r, MC.index(c) + 3, f"=IF({c}{RI}>0,{A}{N['walk']}*{A}{N['phd']}*INDEX({A}{N['ramp']},MIN(12,{c}{RI}))*{A}{N['vol']},0)", fmt=NUM)
rowsum(wm, r); RWK = r; r += 1
put(wm, r, 2, "إجمالي الإيراد قبل الخصومات", bold=True)
for c in MC: put(wm, r, MC.index(c) + 3, f"={c}{RCL}+{c}{RRX}+{c}{RWK}", fmt=NUM, bold=True)
rowsum(wm, r); RGR = r; r += 1
put(wm, r, 2, "(-) خصومات ورفض التأمين")
for c in MC: put(wm, r, MC.index(c) + 3, f"=-({c}{RCL}+{c}{RRX})*{c}{RIM}*{A}{N['rej']}", fmt=NUM)
rowsum(wm, r); RDED = r; r += 1
put(wm, r, 2, "صافي الإيراد", bold=True, fill=LIGHT)
for c in MC: put(wm, r, MC.index(c) + 3, f"={c}{RGR}+{c}{RDED}", fmt=NUM, bold=True, fill=LIGHT)
rowsum(wm, r); RNR = r; r += 1
put(wm, r, 2, "  منه: صافي إيراد التأمين")
for c in MC: put(wm, r, MC.index(c) + 3, f"=({c}{RCL}+{c}{RRX})*{c}{RIM}*(1-{A}{N['rej']})", fmt=NUM)
rowsum(wm, r); RINS = r; r += 1
put(wm, r, 2, "  منه: إيراد نقدي")
for c in MC: put(wm, r, MC.index(c) + 3, f"={c}{RNR}-{c}{RINS}", fmt=NUM)
rowsum(wm, r); RCSH = r; r += 2

section(wm, r, "التكاليف المباشرة", 2, 15); r += 1
put(wm, r, 2, "رواتب ثابتة – أطباء ومقدمو خدمة")
for c in MC:
    terms = "+".join([f"IF({c}${RI}>={A}$C${dr}*({c}${RI}>0),{A}$D${dr}*{A}$I${dr},0)" for dr in range(N["d0"], N["d1"] + 1)])
    put(wm, r, MC.index(c) + 3, f"=IF({c}${RI}>0,({terms})*(1+{A}{N['oh']}),0)", fmt=NUM)
rowsum(wm, r); RDS = r; r += 1
put(wm, r, 2, "عمولات الأطباء (% من إيراد القسم)")
for c in MC:
    terms = "+".join([f"{c}{rev_rows[dr]}*{A}$H${dr}" for dr in range(N["d0"], N["d1"] + 1)])
    put(wm, r, MC.index(c) + 3, f"={terms}", fmt=NUM)
rowsum(wm, r); RCOM = r; r += 1
put(wm, r, 2, "مستهلكات طبية")
for c in MC:
    terms = "+".join([f"{c}{rev_rows[dr]}*{A}$G${dr}" for dr in range(N["d0"], N["d1"] + 1)])
    put(wm, r, MC.index(c) + 3, f"={terms}", fmt=NUM)
rowsum(wm, r); RCON = r; r += 1
put(wm, r, 2, "تكلفة بضاعة الصيدلية")
for c in MC: put(wm, r, MC.index(c) + 3, f"=({c}{RRX}+{c}{RWK})*{A}{N['cogs']}", fmt=NUM)
rowsum(wm, r); RCOGS = r; r += 1
put(wm, r, 2, "إجمالي التكاليف المباشرة", bold=True)
for c in MC: put(wm, r, MC.index(c) + 3, f"=SUM({c}{RDS}:{c}{RCOGS})", fmt=NUM, bold=True)
rowsum(wm, r); RDIR = r; r += 1
put(wm, r, 2, "مجمل الربح", bold=True, fill=LIGHT)
for c in MC: put(wm, r, MC.index(c) + 3, f"={c}{RNR}-{c}{RDIR}", fmt=NUM, bold=True, fill=LIGHT)
rowsum(wm, r); RGP = r; r += 2

section(wm, r, "المصروفات التشغيلية", 2, 15); r += 1
put(wm, r, 2, "رواتب الكادر التمريضي والإداري والمساند")
for c in MC:
    flag = f"(({A}$E${N['s0']}:$E${N['s1']}=1)+({A}$E${N['s0']}:$E${N['s1']}=2)*({c}${RI}>0)+({A}$E${N['s0']}:$E${N['s1']}=3)*({c}${RI}>={A}{N['ph2']}))"
    put(wm, r, MC.index(c) + 3, f"=SUMPRODUCT({A}$F${N['s0']}:$F${N['s1']},{flag})", fmt=NUM)
rowsum(wm, r); RST = r; r += 1
put(wm, r, 2, "الإيجار")
for c in MC: put(wm, r, MC.index(c) + 3, f"={A}$C${N['f0']}", fmt=NUM)
rowsum(wm, r); RRENT = r; r += 1
put(wm, r, 2, "مصروفات ثابتة أخرى")
for c in MC:
    rng_c = f"{A}$C${N['f0']+1}:$C${N['f1']}"; rng_d = f"{A}$D${N['f0']+1}:$D${N['f1']}"
    put(wm, r, MC.index(c) + 3, f"=SUMPRODUCT({rng_c},(({rng_d}=1)+({rng_d}=2)*({c}${RI}>0)))", fmt=NUM)
rowsum(wm, r); RFX = r; r += 1
put(wm, r, 2, "تسويق الإطلاق (أول 3 أشهر)")
for c in MC: put(wm, r, MC.index(c) + 3, f"=IF(AND({c}{RI}>=1,{c}{RI}<=3),{A}{N['launch']},0)", fmt=NUM)
rowsum(wm, r); RLN = r; r += 1
put(wm, r, 2, "رسوم بنكية ونقاط بيع")
for c in MC: put(wm, r, MC.index(c) + 3, f"={c}{RCSH}*{A}{N['pos']}", fmt=NUM)
rowsum(wm, r); RPOS = r; r += 1
put(wm, r, 2, "إجمالي المصروفات التشغيلية", bold=True)
for c in MC: put(wm, r, MC.index(c) + 3, f"=SUM({c}{RST}:{c}{RPOS})", fmt=NUM, bold=True)
rowsum(wm, r); ROPX = r; r += 1
put(wm, r, 2, "الربح التشغيلي EBITDA (قبل حصة المالك وأتعاب الإدارة)", bold=True, fill=LIGHT)
for c in MC: put(wm, r, MC.index(c) + 3, f"={c}{RGP}-{c}{ROPX}", fmt=NUM, bold=True, fill=LIGHT)
rowsum(wm, r); REB = r; r += 1
put(wm, r, 2, "حصة المالك من الإيراد")
for c in MC: put(wm, r, MC.index(c) + 3, f"={c}{RNR}*{A}$C${N['own_r']}", fmt=NUM)
rowsum(wm, r); ROWN = r; r += 1
put(wm, r, 2, "أتعاب إدارة مكين")
for c in MC: put(wm, r, MC.index(c) + 3, f"={c}{RNR}*{A}$C${N['mk_r']}", fmt=NUM)
rowsum(wm, r); RMK = r; r += 1
put(wm, r, 2, "صافي الربح التشغيلي بعد حصة المالك والإدارة", bold=True, fill=LIGHT)
for c in MC: put(wm, r, MC.index(c) + 3, f"={c}{REB}-{c}{ROWN}-{c}{RMK}", fmt=NUM, bold=True, fill=LIGHT)
rowsum(wm, r); RNP = r; r += 1
put(wm, r, 2, "هامش EBITDA")
for c in MC: put(wm, r, MC.index(c) + 3, f"=IF({c}{RNR}>0,{c}{REB}/{c}{RNR},0)", fmt=PCT)
put(wm, r, 15, f"=IF(O{RNR}>0,O{REB}/O{RNR},0)", fmt=PCT, bold=True); r += 2

section(wm, r, "التدفق النقدي", 2, 15); r += 1
put(wm, r, 2, "تحصيلات نقدية")
for c in MC: put(wm, r, MC.index(c) + 3, f"={c}{RCSH}", fmt=NUM)
rowsum(wm, r); RCC = r; r += 1
put(wm, r, 2, "تحصيلات التأمين (بعد مدة التحصيل)")
for i, c in enumerate(MC):
    put(wm, r, i + 3, f"=IF({c}{RM}-{A}{N['lag']}>=1,INDEX($C${RINS}:$N${RINS},{c}{RM}-{A}{N['lag']}),0)", fmt=NUM)
rowsum(wm, r); RIC = r; r += 1
put(wm, r, 2, "(-) مدفوعات التكاليف والمصروفات")
for c in MC: put(wm, r, MC.index(c) + 3, f"=-({c}{RDIR}+{c}{ROPX}+{c}{ROWN}+{c}{RMK})", fmt=NUM)
rowsum(wm, r); RPAY = r; r += 1
put(wm, r, 2, "(-) تكاليف ما قبل الافتتاح")
for c in MC: put(wm, r, MC.index(c) + 3, f"=-SUMIF({A}$D${N['p0']}:$D${N['p1']},{c}{RM},{A}$C${N['p0']}:$C${N['p1']})", fmt=NUM)
rowsum(wm, r); RPO = r; r += 1
put(wm, r, 2, "صافي التدفق النقدي الشهري (قبل التمويل)", bold=True)
for c in MC: put(wm, r, MC.index(c) + 3, f"={c}{RCC}+{c}{RIC}+{c}{RPAY}+{c}{RPO}", fmt=NUM, bold=True)
rowsum(wm, r); RNCF = r; r += 1
put(wm, r, 2, "التدفق التراكمي (احتياج التمويل)", bold=True, fill=LIGHT)
for i, c in enumerate(MC):
    put(wm, r, i + 3, f"={c}{RNCF}" if i == 0 else f"={MC[i-1]}{r}+{c}{RNCF}", fmt=NUM, bold=True, fill=LIGHT)
RCUM = r; r += 1
put(wm, r, 2, "تمويل المستثمر")
for i, c in enumerate(MC): put(wm, r, i + 3, f"=IF({c}{RM}=1,{A}{N['tr1']},0)+IF({c}{RM}={A}{N['tr2m']},{A}{N['cap']}-{A}{N['tr1']},0)", GRN, NUM)
rowsum(wm, r); RFUND = r; r += 1
put(wm, r, 2, "رصيد النقد آخر الشهر", bold=True, fill=LIGHT)
for i, c in enumerate(MC):
    prev = f"{MC[i-1]}{r}" if i else "0"
    put(wm, r, i + 3, f"={prev}+{c}{RNCF}+{c}{RFUND}", fmt=NUM, bold=True, fill=LIGHT)
RCB = r; r += 2

section(wm, r, "مؤشرات 2027", 2, 15); r += 1
put(wm, r, 2, "أقصى احتياج تمويلي (أعمق نقطة في التدفق التراكمي)", bold=True)
put(wm, r, 3, f"=-MIN(0,MIN(C{RCUM}:N{RCUM}))", fmt=NUM, bold=True, fill=YEL); KPEAK = r; r += 1
put(wm, r, 2, "فائض / (عجز) رأس مال المستثمر مقابل الاحتياج", bold=True)
put(wm, r, 3, f"={A}{N['cap']}-C{KPEAK}", fmt=NUM, bold=True); KGAP = r; r += 1
put(wm, r, 2, "مؤشر تجاوز الربح التشغيلي الشهري للصفر (1 = موجب)")
for c in MC: put(wm, r, MC.index(c) + 3, f"=IF(AND({c}{RI}>0,{c}{REB}>0),1,0)", fmt='0')
RFLAG = r; r += 1
put(wm, r, 2, "أول شهر يحقق فيه EBITDA موجب", bold=True)
put(wm, r, 3, f'=IFERROR(INDEX($C$4:$N$4,MATCH(1,C{RFLAG}:N{RFLAG},0)),"بعد ديسمبر 2027")', bold=True); KBE = r; r += 1
put(wm, r, 2, "أدنى رصيد نقدي خلال 2027 (يجب أن يبقى موجباً)", bold=True)
put(wm, r, 3, f"=MIN(C{RCB}:N{RCB})", fmt=NUM, bold=True, fill=YEL); KMINC = r; r += 1
put(wm, r, 2, "رصيد ذمم التأمين المدينة نهاية 2027")
put(wm, r, 3, f"=O{RINS}-O{RIC}", fmt=NUM); KAR = r; r += 1
wm.freeze_panes = "C5"
MR = dict(RNR=RNR, RGR=RGR, RDED=RDED, RCL=RCL, RRX=RRX, RWK=RWK, RINS=RINS, RCSH=RCSH, RDS=RDS, RCOM=RCOM, RCON=RCON,
          RCOGS=RCOGS, RST=RST, RRENT=RRENT, RFX=RFX, RLN=RLN, RPOS=RPOS, REB=REB, ROWN=ROWN, RMK=RMK, RPO=RPO, RNCF=RNCF, RVT=RVT)

# =====================================================================
# 3) 7-YEAR PROJECTION + DEAL WATERFALL
# =====================================================================
wp = sheet("توقعات 7 سنوات")
title(wp, "التوقعات المالية 2027–2033 وتوزيع العوائد بين الأطراف", "2027 من الموازنة الشهرية | 2028+ سنوي على أساس الطاقة الناضجة × نسبة الاستغلال", 10)
wp.column_dimensions["A"].width = 2; wp.column_dimensions["B"].width = 52
YC = [L(c) for c in range(3, 10)]  # C..I
for c in range(3, 11): wp.column_dimensions[L(c)].width = 14
r = 4
put(wp, r, 2, "البند", bold=True, fill=LIGHT)
for i, y in enumerate(years): put(wp, r, 3 + i, str(y), bold=True, fill=LIGHT)
put(wp, r, 10, "الإجمالي 7 سنوات", bold=True, fill=LIGHT); RY = r; r += 1
put(wp, r, 2, "رقم السنة"); [put(wp, r, 3 + i, i + 1, fmt='0') for i in range(7)]; RYI = r; r += 1
put(wp, r, 2, "نسبة الاستغلال من الطاقة الناضجة (2028+)")
for i, v in enumerate([None, 0.85, 0.92, 0.95, 0.95, 0.95, 0.95]):
    if v is None: put(wp, r, 3, "شهري", Font(name=F, italic=True))
    else: put(wp, r, 3 + i, v, BLUE, '0%')
RU = r; r += 1
put(wp, r, 2, "مؤشر الأسعار")
put(wp, r, 3, 1, fmt='0.00'); put(wp, r, 4, 1, fmt='0.00')
for i in range(2, 7): put(wp, r, 3 + i, f"={YC[i-1]}{r}*(1+{A}{N['pg']})", fmt='0.00')
RPI = r; r += 1
put(wp, r, 2, "مؤشر التكاليف")
put(wp, r, 3, 1, fmt='0.00')
for i in range(1, 7): put(wp, r, 3 + i, f"={YC[i-1]}{r}*(1+{A}{N['cg']})", fmt='0.00')
RCI = r; r += 2

def ysum(rr):
    put(wp, rr, 10, f"=SUM(C{rr}:I{rr})", fmt=NUM, bold=True)

def line(label, f27, fy, bold=False, fill=None, total=True, fmt=NUM):
    global r
    put(wp, r, 2, label, bold=bold, fill=fill)
    put(wp, r, 3, f27, GRN if str(f27).startswith("=" + M) else BLK, fmt, bold=bold, fill=fill)
    for i in range(1, 7):
        c = YC[i]; put(wp, r, 3 + i, fy(c, i), fmt=fmt, bold=bold, fill=fill)
    if total: ysum(r)
    rr = r; r += 1; return rr

vol = f"{A}{N['vol']}"
section(wp, r, "قائمة الدخل", 2, 10); r += 1
pYCL = line("إيراد العيادات", f"={M}O{MR['RCL']}", lambda c, i: f"={A}{N['clin_m']}*12*{c}{RU}*{vol}*{c}{RPI}")
pYRX = line("صيدلية – وصفات", f"={M}O{MR['RRX']}", lambda c, i: f"={A}{N['vis_m']}*{A}{N['days']}*12*{c}{RU}*{vol}*{A}{N['cap_rx']}*{A}{N['rxv']}*{c}{RPI}")
pYWK = line("صيدلية – مبيعات الشارع", f"={M}O{MR['RWK']}", lambda c, i: f"={A}{N['walk']}*{A}{N['phd']}*12*{c}{RU}*{vol}*{c}{RPI}")
pYDED = line("(-) خصومات ورفض التأمين", f"={M}O{MR['RDED']}", lambda c, i: f"=-({c}{pYCL}+{c}{pYRX})*{A}{N['ins']}*{A}{N['rej']}")
pYNR = line("صافي الإيراد", f"=SUM(C{pYCL}:C{pYDED})", lambda c, i: f"=SUM({c}{pYCL}:{c}{pYDED})", bold=True, fill=LIGHT)
pYINS = line("  منه: صافي إيراد التأمين", f"={M}O{MR['RINS']}", lambda c, i: f"=({c}{pYCL}+{c}{pYRX})*{A}{N['ins']}*(1-{A}{N['rej']})")
dr0, dr1 = N["d0"], N["d1"]
pYDS = line("رواتب ثابتة – أطباء ومقدمو خدمة", f"={M}O{MR['RDS']}", lambda c, i: f"=SUMPRODUCT({A}$D${dr0}:$D${dr1},{A}$I${dr0}:$I${dr1})*(1+{A}{N['oh']})*12*{c}{RCI}")
pYCOM = line("عمولات الأطباء", f"={M}O{MR['RCOM']}", lambda c, i: f"=SUMPRODUCT({A}$J${dr0}:$J${dr1},{A}$H${dr0}:$H${dr1})*12*{c}{RU}*{vol}*{c}{RPI}")
pYCON = line("مستهلكات طبية", f"={M}O{MR['RCON']}", lambda c, i: f"=SUMPRODUCT({A}$J${dr0}:$J${dr1},{A}$G${dr0}:$G${dr1})*12*{c}{RU}*{vol}*{c}{RPI}")
pYCOGS = line("تكلفة بضاعة الصيدلية", f"={M}O{MR['RCOGS']}", lambda c, i: f"=({c}{pYRX}+{c}{pYWK})*{A}{N['cogs']}")
pYST = line("رواتب الكادر التمريضي والإداري", f"={M}O{MR['RST']}", lambda c, i: f"={A}{N['staff_m']}*12*{c}{RCI}")
pYRENT = line("الإيجار", f"={M}O{MR['RRENT']}", lambda c, i: f"={A}{N['rent']}*(1+{A}{N['resc']})^{i}")
pYFX = line("مصروفات ثابتة أخرى + تسويق", f"={M}O{MR['RFX']}+{M}O{MR['RLN']}", lambda c, i: f"=({A}{N['fx_m']}-{A}$C${N['f0']})*12*{c}{RCI}")
pYPOS = line("رسوم بنكية", f"={M}O{MR['RPOS']}", lambda c, i: f"=({c}{pYNR}-{c}{pYINS})*{A}{N['pos']}")
pYTC = line("إجمالي التكاليف والمصروفات", f"=SUM(C{pYDS}:C{pYPOS})", lambda c, i: f"=SUM({c}{pYDS}:{c}{pYPOS})", bold=True)
pYEB = line("EBITDA (قبل حصة المالك وأتعاب الإدارة)", f"=C{pYNR}-C{pYTC}", lambda c, i: f"={c}{pYNR}-{c}{pYTC}", bold=True, fill=LIGHT)
pYM = line("هامش EBITDA", f"=IF(C{pYNR}>0,C{pYEB}/C{pYNR},0)", lambda c, i: f"=IF({c}{pYNR}>0,{c}{pYEB}/{c}{pYNR},0)", total=False, fmt=PCT)
def capped(c, key, other):
    own = f"{A}{c}{N[key]}"; oth = f"{A}{c}{N[other]}"
    return f"=MIN({c}{pYNR}*{own},{A}{N['fcap']}*MAX(0,{c}{pYEB})*IF({own}+{oth}>0,{own}/({own}+{oth}),0))"
pYOWN = line("حصة المالك من الإيراد (بحد أقصى من EBITDA)", capped("C", "own_r", "mk_r"), lambda c, i: capped(c, "own_r", "mk_r"))
pYMK = line("أتعاب إدارة مكين (بحد أقصى من EBITDA)", capped("C", "mk_r", "own_r"), lambda c, i: capped(c, "mk_r", "own_r"))
pYPBT = line("الربح بعد حصة المالك والأتعاب", f"=C{pYEB}-C{pYOWN}-C{pYMK}", lambda c, i: f"={c}{pYEB}-{c}{pYOWN}-{c}{pYMK}", bold=True)
pYZ = line("(-) الزكاة", f"=-MAX(0,C{pYPBT})*{A}{N['zak']}", lambda c, i: f"=-MAX(0,{c}{pYPBT})*{A}{N['zak']}")
pYNI = line("صافي الربح", f"=C{pYPBT}+C{pYZ}", lambda c, i: f"={c}{pYPBT}+{c}{pYZ}", bold=True, fill=LIGHT)
r += 1
section(wp, r, "التدفق النقدي والتوزيعات", 2, 10); r += 1
pYPO = line("(-) تكاليف ما قبل الافتتاح", f"={M}O{MR['RPO']}", lambda c, i: "=0")
pYRES = line("(-) احتياطي صيانة واستبدال أجهزة", "=0", lambda c, i: f"=-{c}{pYNR}*{A}{N['mres']}")
pYAR = line("(-) التغير في ذمم التأمين (2033: تحصيل الرصيد المتبقي)", f"=-{M}C{KAR}", lambda c, i: f"={YC[i-1]}{pYINS}*{A}{N['lag']}/12" if i == 6 else f"=-({c}{pYINS}*{A}{N['lag']}/12-IF({i}=1,{M}$C${KAR},{YC[i-1]}{pYINS}*{A}{N['lag']}/12))")
pYDEF = r; r += 1  # placeholder row: (+) Makeen fee deferred (filled after waterfall rows exist)
pYFCF = line("التدفق النقدي الحر", f"=C{pYNI}+C{pYPO}+C{pYRES}+C{pYAR}+C{pYDEF}", lambda c, i: f"={c}{pYNI}+{c}{pYPO}+{c}{pYRES}+{c}{pYAR}+{c}{pYDEF}", bold=True, fill=LIGHT)
put(wp, r, 2, "نقد أول السنة"); put(wp, r, 3, f"={A}{N['cap']}", GRN, NUM)
pYOC = r; r += 1
put(wp, r, 2, "النقد القابل للتوزيع (فوق الحد الأدنى)", bold=True)
put(wp, r, 3, 0, BLUE, NUM)
for i in range(1, 7):
    c = YC[i]; res = f"IF({c}{RY}=\"2033\",0,{A}{N['minc']})"
    put(wp, r, 3 + i, f"=MAX(0,{c}{pYOC}+{c}{pYFCF}-{res})", fmt=NUM, bold=True)
ysum(r); pYD = r; r += 1
put(wp, r, 2, "نقد آخر السنة")
for i in range(7):
    c = YC[i]; put(wp, r, 3 + i, f"={c}{pYOC}+{c}{pYFCF}-{c}{pYD}", fmt=NUM)
pYCC = r; r += 1
for i in range(1, 7): put(wp, pYOC, 3 + i, f"={YC[i-1]}{pYCC}", fmt=NUM)
r += 1
section(wp, r, "شلال التوزيع (Waterfall)", 2, 10); r += 1
put(wp, r, 2, "رأس مال المستثمر المتبقي للاسترداد – أول السنة"); put(wp, r, 3, f"={A}{N['cap']}", GRN, NUM); pWR = r; r += 1
put(wp, r, 2, "توزيع المرحلة 1 (حتى الاسترداد)")
for i in range(7):
    c = YC[i]; put(wp, r, 3 + i, f"=MIN({c}{pYD},{c}{pWR}/{A}{N['t1i']})", fmt=NUM)
ysum(r); pWD1 = r; r += 1
put(wp, r, 2, "أتعاب مكين المؤجلة – رصيد أول السنة"); put(wp, r, 3, 0, BLUE, NUM); pDB = r; r += 1
put(wp, r, 2, "سداد أتعاب مكين المؤجلة (بعد الاسترداد فقط)")
for i in range(7):
    c = YC[i]; put(wp, r, 3 + i, f"=MIN({c}{pYD}-{c}{pWD1},{c}{pDB}+{c}{pYDEF})", fmt=NUM)
ysum(r); pCU = r; r += 1
put(wp, r, 2, "أتعاب مكين المؤجلة – رصيد آخر السنة")
for i in range(7):
    c = YC[i]; put(wp, r, 3 + i, f"={c}{pDB}+{c}{pYDEF}-{c}{pCU}", fmt=NUM)
pDE = r; r += 1
for i in range(1, 7): put(wp, pDB, 3 + i, f"={YC[i-1]}{pDE}", fmt=NUM)
put(wp, r, 2, "توزيع المرحلة 2 (بعد الاسترداد وسداد المؤجل)")
for i in range(7):
    c = YC[i]; put(wp, r, 3 + i, f"={c}{pYD}-{c}{pWD1}-{c}{pCU}", fmt=NUM)
ysum(r); pWD2 = r; r += 1
put(wp, r, 2, "رأس المال المتبقي – آخر السنة")
for i in range(7):
    c = YC[i]; put(wp, r, 3 + i, f"={c}{pWR}-{c}{pWD1}*{A}{N['t1i']}", fmt=NUM)
pWRC = r; r += 1
for i in range(1, 7): put(wp, pWR, 3 + i, f"={YC[i-1]}{pWRC}", fmt=NUM)
r += 1

put(wp, pYDEF, 2, "(+) أتعاب مكين المستحقة غير المدفوعة (مؤجلة حتى استرداد المستثمر)")
for i in range(7):
    c = YC[i]; put(wp, pYDEF, 3 + i, f"=IF({c}{pWR}>0,{c}{pYMK},0)", fmt=NUM)
ysum(pYDEF)
section(wp, r, "عوائد كل طرف", 2, 10); r += 1
put(wp, r, 2, "المستثمر", bold=True, fill=LIGHT); r += 1
put(wp, r, 2, "التدفق للمستثمر (سالب = رأس المال)")
for i in range(7):
    c = YC[i]; base = f"{c}{pWD1}*{A}{N['t1i']}+{c}{pWD2}*{A}{N['t2i']}"
    put(wp, r, 3 + i, f"=-{A}{N['cap']}+{base}" if i == 0 else f"={base}", fmt=NUM)
ysum(r); pINV = r; r += 1
put(wp, r, 2, "التراكمي")
for i in range(7):
    c = YC[i]; put(wp, r, 3 + i, f"={c}{pINV}" if i == 0 else f"={YC[i-1]}{r}+{c}{pINV}", fmt=NUM)
pINVC = r; r += 1
put(wp, r, 2, "مؤشر الاسترداد (1 = استرد)")
for i in range(7): put(wp, r, 3 + i, f"=IF({YC[i]}{pINVC}>=0,1,0)", fmt='0')
pINVF = r; r += 2
put(wp, r, 2, "المالك", bold=True, fill=LIGHT); r += 1
put(wp, r, 2, "حصة الإيراد")
for i in range(7): put(wp, r, 3 + i, f"={YC[i]}{pYOWN}", fmt=NUM)
ysum(r); pO1 = r; r += 1
put(wp, r, 2, "حصة الأرباح (المرحلة 2)")
for i in range(7): put(wp, r, 3 + i, f"={YC[i]}{pWD2}*{A}{N['t2o']}", fmt=NUM)
ysum(r); pO2 = r; r += 1
put(wp, r, 2, "إجمالي ما يستلمه المالك", bold=True)
for i in range(7): put(wp, r, 3 + i, f"={YC[i]}{pO1}+{YC[i]}{pO2}", fmt=NUM, bold=True)
ysum(r); pOT = r; r += 1
put(wp, r, 2, "التراكمي مقابل استثماره (6.5 مليون)")
for i in range(7):
    c = YC[i]; put(wp, r, 3 + i, f"=-{A}{N['own_inv']}+{c}{pOT}" if i == 0 else f"={YC[i-1]}{r}+{c}{pOT}", fmt=NUM)
pOC = r; r += 1
put(wp, r, 2, "مؤشر الاسترداد (1 = استرد)")
for i in range(7): put(wp, r, 3 + i, f"=IF({YC[i]}{pOC}>=0,1,0)", fmt='0')
pOF = r; r += 1
put(wp, r, 2, "إيجار كان سيدفعه المالك ويتحمله التشغيل الآن (توفير)")
for i in range(7): put(wp, r, 3 + i, f"={YC[i]}{pYRENT}", fmt=NUM)
ysum(r); pORENT = r; r += 1
put(wp, r, 2, "مقارنة: عرض الإعلان 40% من صافي الدخل")
for i in range(7): put(wp, r, 3 + i, f"=MAX(0,{YC[i]}{pYEB})*(1-{A}{N['zak']})*{A}{N['own_ad']}", fmt=NUM)
ysum(r); pOAD = r; r += 2
put(wp, r, 2, "مكين", bold=True, fill=LIGHT); r += 1
put(wp, r, 2, "أتعاب الإدارة المدفوعة نقداً (الجارية بعد الاسترداد + سداد المؤجل)")
for i in range(7): put(wp, r, 3 + i, f"={YC[i]}{pYMK}-{YC[i]}{pYDEF}+{YC[i]}{pCU}", fmt=NUM)
ysum(r); pM1 = r; r += 1
put(wp, r, 2, "حصة الأرباح (المرحلتان)")
for i in range(7): put(wp, r, 3 + i, f"={YC[i]}{pWD1}*(1-{A}{N['t1i']})+{YC[i]}{pWD2}*{A}{N['t2m']}", fmt=NUM)
ysum(r); pM2 = r; r += 1
put(wp, r, 2, "إجمالي مكين", bold=True)
for i in range(7): put(wp, r, 3 + i, f"={YC[i]}{pM1}+{YC[i]}{pM2}", fmt=NUM, bold=True)
ysum(r); pMT = r; r += 1
wp.freeze_panes = "C5"

# =====================================================================
# 4) DASHBOARD
# =====================================================================
wd = sheet("لوحة الملخص")
wb.move_sheet("لوحة الملخص", offset=-3)
title(wd, "مجمع تشافي الطبي – لوحة الملخص التنفيذي", "تتحدث تلقائياً مع تغيير السيناريو أو الافتراضات", 6)
wd.column_dimensions["A"].width = 2; wd.column_dimensions["B"].width = 58; wd.column_dimensions["C"].width = 20
wd.column_dimensions["D"].width = 50
r = 4
put(wd, r, 2, "السيناريو النشط", bold=True)
put(wd, r, 3, f'=CHOOSE({A}{N["sel"]},"أساسي – 60 يوم تجهيز","تأخير ترخيص – 120 يوم","متحفظ – 120 يوم وطلب أقل 20%","متفائل – 60 يوم وطلب أعلى 15%")', bold=True, fill=YEL)
r += 1
put(wd, r, 2, "نموذج تعاقد الأطباء", bold=True)
put(wd, r, 3, f'=CHOOSE({A}{N["opm"]},"رواتب ثابتة + عمولة","شراكة أطباء (نسبة من الإيراد)")', bold=True, fill=YEL)
r += 2
kp = [
    ("موازنة 2027", None, None),
    ("صافي إيراد 2027", f"={P}C{pYNR}", NUM),
    ("EBITDA 2027", f"={P}C{pYEB}", NUM),
    ("أول شهر EBITDA موجب", f"={M}C{KBE}", None),
    ("أقصى احتياج تمويلي (ذروة العجز التراكمي)", f"={M}C{KPEAK}", NUM),
    ("رأس مال المستثمر", f"={A}{N['cap']}", NUM),
    ("فائض/(عجز) التمويل", f"={M}C{KGAP}", NUM),
    ("أدنى رصيد نقدي خلال 2027 (مع توقيت الدفعتين)", f"={M}C{KMINC}", NUM),
    ("عدد الحصص الاستثمارية", f"={A}{N['cap']}/{A}{N['unit']}", '0.0'),
    ("السنة الناضجة (2030)", None, None),
    ("صافي الإيراد 2030", f"={P}F{pYNR}", NUM),
    ("EBITDA 2030", f"={P}F{pYEB}", NUM),
    ("هامش EBITDA 2030", f"={P}F{pYM}", PCT),
    ("المستثمر (7 سنوات)", None, None),
    ("إجمالي التوزيعات للمستثمر", f"=SUM({P}D{pINV}:I{pINV})", NUM),
    ("مضاعف رأس المال (MOIC)", f"=SUM({P}D{pINV}:I{pINV})/{A}{N['cap']}", MULT),
    ("معدل العائد الداخلي IRR", f"=IFERROR(IRR({P}C{pINV}:I{pINV}),0)", PCT),
    ("سنة استرداد رأس المال", f'=IFERROR(INDEX({P}C{RY}:I{RY},MATCH(1,{P}C{pINVF}:I{pINVF},0)),"بعد 2033")', None),
    ("عائد الحصة الواحدة خلال 7 سنوات (إجمالي المستلم)", f"=SUM({P}D{pINV}:I{pINV})/({A}{N['cap']}/{A}{N['unit']})", NUM),
    ("المالك (7 سنوات)", None, None),
    ("إجمالي ما يستلمه المالك", f"={P}J{pOT}", NUM),
    ("سنة استرداد الـ 6.5 مليون", f'=IFERROR(INDEX({P}C{RY}:I{RY},MATCH(1,{P}C{pOF}:I{pOF},0)),"بعد 2033")', None),
    ("الإيجار الذي يتحمله التشغيل بدلاً من المالك", f"={P}J{pORENT}", NUM),
    ("المنفعة الاقتصادية الكلية للمالك (مستلم + إيجار موفّر)", f"={P}J{pOT}+{P}J{pORENT}", NUM),
    ("للمقارنة: عرض الإعلان (40% من صافي الدخل)", f"={P}J{pOAD}", NUM),
    ("مكين (7 سنوات)", None, None),
    ("أتعاب الإدارة", f"={P}J{pM1}", NUM),
    ("حصة الأرباح", f"={P}J{pM2}", NUM),
    ("إجمالي مكين", f"={P}J{pMT}", NUM),
]
for lab, f, fmt in kp:
    if f is None:
        section(wd, r, lab, 2, 4)
    else:
        put(wd, r, 2, lab); x = put(wd, r, 3, f, GRN, fmt); x.alignment = Alignment(horizontal="left")
    r += 1
DASH_ROWS = r

# =====================================================================
# 5) SCENARIOS SNAPSHOT (filled later)
# =====================================================================
ws_ = sheet("السيناريوهات")
title(ws_, "مقارنة السيناريوهات – لقطة ثابتة", "قيم ثابتة محسوبة بتشغيل النموذج على كل سيناريو؛ للتحديث غيّر خلية السيناريو في الافتراضات واقرأ لوحة الملخص", 7)
ws_.column_dimensions["A"].width = 2; ws_.column_dimensions["B"].width = 50
for c in "CDEF": ws_.column_dimensions[c].width = 22

for w in wb.worksheets:
    for row in w.iter_rows():
        for c in row:
            if c.value is not None and c.font.name != F:
                c.font = Font(name=F, bold=c.font.bold, color=c.font.color, size=c.font.size, italic=c.font.italic)

wb.save(OUT)
print("saved", OUT)
