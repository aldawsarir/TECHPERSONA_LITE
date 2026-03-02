from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "techpersona_secret_key"

# ===== بيانات المستخدمين =====
USERS = {
    "admin": "1234",
    "student": "pass"
}

# ===== الشخصيات التقنية =====
PERSONAS = {
    "debugging": {
        "name": "The Bug Hunter",
        "title_ar": "صائدة الأخطاء",
        "description": "أنتِ شخصية تحليلية ودقيقة تجدين متعة حقيقية في تتبع الأخطاء وإصلاحها. تمتلكين صبراً عالياً وعقلاً منطقياً يساعدك على حل أعقد المشكلات.",
        "study_path": "هندسة البرمجيات، اختبار البرمجيات (Software Testing)، ضمان الجودة (QA).",
        "career_path": "مهندسة اختبار برمجيات، محللة جودة، مطورة Backend.",
        "skills": "Python، Unit Testing، Debugging Tools، Git، SQL.",
        "motivation": "كل خطأ تصلحينه يجعل العالم الرقمي أفضل. أنتِ الحارسة الصامتة لجودة البرمجيات! 💪"
    },
    "data": {
        "name": "The Data Explorer",
        "title_ar": "مستكشفة البيانات",
        "description": "أنتِ فضولية وتحبين الأرقام والأنماط. تجدين في البيانات قصصاً مخفية وتستمتعين باستخراج رؤى تساعد في اتخاذ القرارات.",
        "study_path": "علم البيانات (Data Science)، الذكاء الاصطناعي، التعلم الآلي.",
        "career_path": "محللة بيانات، عالمة بيانات، مهندسة ذكاء اصطناعي.",
        "skills": "Python، Pandas، Matplotlib، SQL، Machine Learning أساسيات.",
        "motivation": "البيانات هي النفط الجديد، وأنتِ من تملكين مفتاح استخراجه! 🌟"
    },
    "uiux": {
        "name": "The Creative Designer",
        "title_ar": "المصممة الإبداعية",
        "description": "أنتِ إبداعية وتهتمين بتجربة المستخدم وجمالية الواجهات. تؤمنين بأن التقنية يجب أن تكون جميلة وسهلة الاستخدام.",
        "study_path": "تصميم تجربة المستخدم (UX/UI)، تطوير الواجهات الأمامية (Frontend).",
        "career_path": "مصممة UI/UX، مطورة Frontend، مصممة منتجات رقمية.",
        "skills": "Figma، HTML، CSS، JavaScript، Adobe XD.",
        "motivation": "أنتِ من تجعل التقنية إنسانية! كل واجهة تصممينها تلمس حياة آلاف المستخدمين. 🎨"
    },
    "planning": {
        "name": "The System Architect",
        "title_ar": "مهندسة الأنظمة",
        "description": "أنتِ استراتيجية وترين الصورة الكاملة دائماً. تتفوقين في تصميم الأنظمة وتنظيم المشاريع وربط الأجزاء ببعضها.",
        "study_path": "هندسة البرمجيات، إدارة المشاريع التقنية، هندسة الأنظمة.",
        "career_path": "مهندسة أنظمة، مديرة مشاريع تقنية، مهندسة Solutions.",
        "skills": "System Design، UML، Project Management، Python، SQL.",
        "motivation": "أنتِ من تبني الأساس الذي تقوم عليه التطبيقات العظيمة! 🏗️"
    }
}

# ===== ROUTES =====

@app.route("/")
@app.route("/home")
def home():
    return render_template("home.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if "username" in session:
        return redirect(url_for("index"))

    error = None
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        confirm  = request.form.get("confirm_password", "").strip()

        if not username or not password:
            error = "يرجى تعبئة جميع الحقول"
        elif len(username) < 3:
            error = "اسم المستخدم يجب أن يكون 3 أحرف على الأقل"
        elif len(password) < 4:
            error = "كلمة المرور يجب أن تكون 4 أحرف على الأقل"
        elif password != confirm:
            error = "كلمة المرور وتأكيدها غير متطابقتين ❌"
        elif username in USERS:
            error = "اسم المستخدم موجود بالفعل، جربي اسماً آخر"
        else:
            USERS[username] = password
            session["username"] = username
            return redirect(url_for("index"))

    return render_template("register.html", error=error)


@app.route("/login", methods=["GET", "POST"])
def login():
    if "username" in session:
        return redirect(url_for("index"))

    error = None
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        if username in USERS and USERS[username] == password:
            session["username"] = username
            return redirect(url_for("index"))
        else:
            error = "اسم المستخدم أو كلمة المرور غير صحيحة ❌"

    return render_template("login.html", error=error)


@app.route("/index", methods=["GET", "POST"])
def index():
    if "username" not in session:
        return redirect(url_for("login"))
    return render_template("index.html")


@app.route("/result", methods=["POST"])
def result():
    if "username" not in session:
        return redirect(url_for("login"))

    q1 = request.form.get("q1", "debugging")
    q2 = request.form.get("q2", "")
    q3 = request.form.get("q3", "")
    q4 = request.form.get("q4", "")

    scores = {"debugging": 0, "data": 0, "uiux": 0, "planning": 0}

    q1_map = {"debugging": {"debugging": 3, "planning": 1}, "data": {"data": 3}, "uiux": {"uiux": 3}, "planning": {"planning": 3, "data": 1}}
    q2_map = {"logical": {"data": 3, "planning": 1}, "creative": {"uiux": 3, "debugging": 1}, "exploratory": {"debugging": 3, "uiux": 1}, "systemic": {"planning": 3, "data": 1}}
    q3_map = {"alone": {"debugging": 2, "data": 1}, "team": {"uiux": 2, "planning": 1}, "mixed": {"planning": 2, "data": 1}}
    q4_map = {"security": {"debugging": 3}, "insights": {"data": 3}, "experience": {"uiux": 3}, "structure": {"planning": 3}}

    for mapping, answer in [(q1_map, q1), (q2_map, q2), (q3_map, q3), (q4_map, q4)]:
        if answer in mapping:
            for persona, pts in mapping[answer].items():
                scores[persona] += pts

    best_key = max(scores, key=scores.get)
    persona  = PERSONAS[best_key]
    username = session.get("username", "زائرة")

    return render_template("result.html", username=username, persona=persona)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)