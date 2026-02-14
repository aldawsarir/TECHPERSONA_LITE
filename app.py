from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "your_secret_key"  # ضروري لاستخدام الجلسات

# تعريف الشخصيات التقنية
PERSONAS = {
    "hacker": {
        "name": "The Hacker",
        "title_ar": "الهاكر",
        "description": "تحبين التجربة، كسر الحدود، واكتشاف الثغرات. تستمتعين بفهم الأنظمة من الداخل.",
        "study_path": "مسار مقترح: أمن سيبراني، شبكات، أنظمة تشغيل، برمجة منخفضة المستوى.",
        "career_path": "مسار وظيفي: مختبرة اختراق، محللة أمن معلومات، مهندسة أمن.",
        "skills": "المهارات الأساسية: برمجة (Python, C)، مفاهيم الشبكات، أنظمة التشغيل، أساسيات التشفير.",
        "motivation": "أنتِ تملكين فضولًا قويًا وقدرة على التفكير خارج الصندوق — استثمري هذا الشغف في بناء مسار قوي في الأمن السيبراني."
    },
    "analyst": {
        "name": "The Analyst",
        "title_ar": "المحللة",
        "description": "تحبين الأرقام، المنطق، وتحليل البيانات لاستخراج أنماط ونتائج.",
        "study_path": "مسار مقترح: علم البيانات، تحليل البيانات، الإحصاء، تعلم الآلة.",
        "career_path": "مسار وظيفي: محللة بيانات، عالمة بيانات، محللة أعمال.",
        "skills": "المهارات الأساسية: Python، SQL، أساسيات الإحصاء، أدوات تحليل البيانات (مثل Pandas, Excel).",
        "motivation": "قدرتك على رؤية الصورة الكبيرة من خلال الأرقام ميزة قوية — يمكنكِ تحويل البيانات إلى قرارات مؤثرة."
    },
    "designer": {
        "name": "The Designer",
        "title_ar": "المصممة",
        "description": "تهتمين بتجربة المستخدم، الجماليات، وكيف يتفاعل الناس مع الأنظمة.",
        "study_path": "مسار مقترح: واجهات وتجربة المستخدم (UI/UX)، تصميم تفاعلي، أساسيات البرمجة للواجهات.",
        "career_path": "مسار وظيفي: مصممة تجربة مستخدم، مصممة واجهات، مصممة منتجات رقمية.",
        "skills": "المهارات الأساسية: مبادئ التصميم، أدوات تصميم (Figma, Adobe XD)، فهم سلوك المستخدم.",
        "motivation": "حساسيتك للتفاصيل وتجربة المستخدم تجعل منكِ عنصرًا أساسيًا في بناء منتجات يحبها الناس."
    },
    "architect": {
        "name": "The Architect",
        "title_ar": "المهندسة المعمارية التقنية",
        "description": "تحبين التخطيط، تصميم الأنظمة، وربط الأجزاء معًا بصورة متكاملة.",
        "study_path": "مسار مقترح: هندسة البرمجيات، تصميم الأنظمة، بنية الأنظمة الموزعة.",
        "career_path": "مسار وظيفي: مهندسة برمجيات، مهندسة حلول، مهندسة بنية أنظمة.",
        "skills": "المهارات الأساسية: مبادئ هندسة البرمجيات، أنماط التصميم، فهم دورة حياة تطوير البرمجيات.",
        "motivation": "قدرتك على رؤية النظام ككل والتفكير على مستوى عالٍ تساعدك في بناء حلول قوية وقابلة للتوسع."
    }
}

@app.route("/")
@app.route("/home")
def home():
    return render_template("home.html")

@app.route("/index", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        username = request.form.get("username")
        if username:
            session["username"] = username
            return render_template("index.html")
        else:
            return redirect(url_for("home"))
    return render_template("index.html")

@app.route("/result", methods=["POST"])
def result():
    q1 = request.form.get("q1")
    q2 = request.form.get("q2")
    q3 = request.form.get("q3")
    q4 = request.form.get("q4")

    scores = {
        "hacker": 0,
        "analyst": 0,
        "designer": 0,
        "architect": 0
    }

    if q1 == "debugging":
        scores["hacker"] += 2
        scores["architect"] += 1
    elif q1 == "data":
        scores["analyst"] += 2
    elif q1 == "uiux":
        scores["designer"] += 2
    elif q1 == "planning":
        scores["architect"] += 2

    if q2 == "logical":
        scores["analyst"] += 2
        scores["architect"] += 1
    elif q2 == "creative":
        scores["designer"] += 2
        scores["hacker"] += 1
    elif q2 == "exploratory":
        scores["hacker"] += 2
    elif q2 == "systemic":
        scores["architect"] += 2

    if q3 == "alone":
        scores["hacker"] += 1
        scores["analyst"] += 1
    elif q3 == "team":
        scores["designer"] += 1
        scores["architect"] += 1
    elif q3 == "mixed":
        scores["analyst"] += 1
        scores["architect"] += 1

    if q4 == "security":
        scores["hacker"] += 2
    elif q4 == "insights":
        scores["analyst"] += 2
    elif q4 == "experience":
        scores["designer"] += 2
    elif q4 == "structure":
        scores["architect"] += 2

    best_persona_key = max(scores, key=scores.get)
    best_persona = PERSONAS[best_persona_key]
    username = session.get("username", "المستخدمة")

    return render_template("result.html", persona=best_persona, username=username)

if __name__ == "__main__":
    app.run(debug=True)
