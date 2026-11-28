"""Courses, the blackboard worked examples, and shared copy.

Copy about how classes run is drafted from the feature list on SR Sir's
current site (live online classes, full syllabus, practice sets, mentor
support, progress reports). Have him read it once and correct anything.
"""

# ---------------------------------------------------------------- blackboard figures
# Chalk line drawings. Stroke colour comes from CSS; class "y" = yellow chalk.
FIGS = {
    "projectile": (
        '<svg viewBox="0 0 220 96" class="fig" role="img" aria-label="Path of the ball">'
        '<path d="M10 84H210"/><path class="dash" d="M24 84Q110 -44 196 84"/>'
        '<path class="y" d="M24 84L50 50M41 53l9-3l-2 9"/>'
        '<path d="M46 84A22 22 0 0 0 37 67"/>'
        '<text x="52" y="78">30°</text><text x="104" y="16">H</text>'
        '<g class="ball-x"><circle class="ball-y yf" cx="24" cy="84" r="5"/></g></svg>'),
    "scooter": (
        '<svg viewBox="0 0 220 96" class="fig" role="img" aria-label="Scooter speeding up along a straight road">'
        '<path d="M14 68H206"/><circle cx="30" cy="59" r="7"/>'
        '<path class="y" d="M44 59H150M141 53l10 6l-10 6"/>'
        '<text x="16" y="38">u = 0</text><text x="122" y="38">v = 20 m/s</text><text x="84" y="90">t = 10 s</text></svg>'),
    "parallel": (
        '<svg viewBox="0 0 220 96" class="fig" role="img" aria-label="Two resistors in parallel">'
        '<path d="M16 48H60M160 48H204M60 24V72M160 24V72M60 24H88M132 24H160M60 72H88M132 72H160"/>'
        '<rect x="88" y="15" width="44" height="18" rx="2"/><rect x="88" y="63" width="44" height="18" rx="2"/>'
        '<text x="97" y="29">6 Ω</text><text x="97" y="77">3 Ω</text><text class="yt" x="12" y="38">12 V</text></svg>'),
    "capacitor": (
        '<svg viewBox="0 0 220 96" class="fig" role="img" aria-label="Three capacitors in series">'
        '<path d="M12 50H52M60 50H100M108 50H148M156 50H208"/>'
        '<path d="M52 32V68M60 32V68M100 32V68M108 32V68M148 32V68M156 32V68"/>'
        '<text x="40" y="24">2 μF</text><text x="88" y="24">3 μF</text><text x="136" y="24">6 μF</text>'
        '<text class="yt" x="78" y="90">12 V</text></svg>'),
    "rolling": (
        '<svg viewBox="0 0 220 96" class="fig" role="img" aria-label="Sphere rolling down an incline">'
        '<path d="M20 84H200L20 24Z"/><circle cx="72" cy="26.5" r="14"/>'
        '<path class="y" d="M96 34L134 47M124 40l10 7l-12 2"/>'
        '<text x="118" y="34">a</text><text x="122" y="80">30°</text></svg>'),
    "stretch": (
        '<svg viewBox="0 0 220 96" class="fig" role="img" aria-label="A wire before and after stretching">'
        '<rect x="16" y="20" width="84" height="16" rx="8"/><text x="110" y="33">L,  R</text>'
        '<rect class="y" x="16" y="58" width="168" height="8" rx="4"/><text class="yt" x="192" y="67">2L</text></svg>'),
    "debroglie": (
        '<svg viewBox="0 0 220 96" class="fig" role="img" aria-label="Matter wave of an electron">'
        '<path d="M14 44q12-36 24 0t24 0t24 0t24 0t24 0t24 0t24 0"/>'
        '<path class="y" d="M14 82H62M14 76v12M62 76v12"/><text class="yt" x="33" y="76">λ</text>'
        '<circle class="yf" cx="200" cy="44" r="5"/></svg>'),
    "pendulum": (
        '<svg viewBox="0 0 220 96" class="fig" role="img" aria-label="Simple pendulum">'
        '<path d="M70 10H150M110 10L146 70"/><path class="dash" d="M110 10V84"/>'
        '<path d="M110 36A26 26 0 0 0 123.4 32.3"/><circle class="yf" cx="146" cy="70" r="8"/>'
        '<text x="140" y="38">L = 1 m</text></svg>'),
    "drop": (
        '<svg viewBox="0 0 220 96" class="fig" role="img" aria-label="Ball dropped from a height">'
        '<path d="M30 86H190"/><circle class="yf" cx="110" cy="14" r="7"/>'
        '<path class="dash" d="M110 26V78"/><path d="M104 72l6 9l6-9"/>'
        '<text x="122" y="54">5 m</text></svg>'),
}

# ---------------------------------------------------------------- blackboard worked examples
# Every number here has been checked. If you edit one, re-check it.
BOARDS = {
    "projectile": dict(
        q="A ball is thrown at 20 m/s, 30° above the ground. How far away does it land? (g = 10 m/s²)",
        lines=["T = 2u sin θ ÷ g = 2 s", "R = u cos θ × T = 20√3 m"],
        ans="R ≈ 34.6 m"),
    "scooter": dict(
        q="A scooter starts from rest and reaches 20 m/s in 10 s. Find its acceleration and the distance covered.",
        lines=["a = (v − u) ÷ t = 20 ÷ 10", "s = ut + ½at² = ½ × 2 × 10²"],
        ans="a = 2 m/s²,  s = 100 m"),
    "parallel": dict(
        q="6 Ω and 3 Ω resistors are joined in parallel across a 12 V battery. Find the total current.",
        lines=["1/R = 1/6 + 1/3 = 1/2,  so R = 2 Ω", "I = V ÷ R = 12 ÷ 2"],
        ans="I = 6 A"),
    "capacitor": dict(
        q="Capacitors of 2 μF, 3 μF and 6 μF are joined in series across 12 V. Find the charge on each.",
        lines=["1/C = 1/2 + 1/3 + 1/6 = 1,  so C = 1 μF", "Q = CV = 1 μF × 12 V"],
        ans="Q = 12 μC"),
    "rolling": dict(
        q="A solid sphere rolls without slipping down a 30° incline. Find its acceleration. (g = 10 m/s²)",
        lines=["a = g sin θ ÷ (1 + I/MR²)", "I = ⅖MR²,  so a = (5/7) g sin θ"],
        ans="a = 25/7 ≈ 3.6 m/s²"),
    "stretch": dict(
        q="A wire of resistance R is stretched to twice its length. What is its new resistance?",
        lines=["Volume stays the same, so the area halves", "R′ = ρ(2L) ÷ (A/2) = 4ρL/A"],
        ans="R′ = 4R"),
    "debroglie": dict(
        q="Find the de Broglie wavelength of an electron accelerated through 100 V.",
        lines=["λ = h ÷ √(2meV)", "For an electron, λ = 1.227 ÷ √V nm"],
        ans="λ ≈ 0.123 nm"),
    "pendulum": dict(
        q="Find the time period of a simple pendulum 1 m long. (Take g = π² m/s²)",
        lines=["T = 2π√(L/g)", "T = 2π × √(1/π²) = 2π ÷ π"],
        ans="T = 2 s"),
    "drop": dict(
        q="A ball is dropped from a height of 5 m. How fast is it moving just before it lands? (g = 10 m/s²)",
        lines=["Energy is conserved: mgh = ½mv²", "v = √(2gh) = √(2 × 10 × 5)"],
        ans="v = 10 m/s"),
}

# ---------------------------------------------------------------- how a class runs (a real sequence)
STEPS = [
    ("Concept", "SR Sir explains the idea on the board, starting from something the student already knows."),
    ("Worked examples", "He solves the standard problems step by step, written the way an examiner wants to see them."),
    ("Your turn", "Students try questions during the class and ask doubts the moment they come up."),
    ("Practice set", "A set of problems to finish before the next class, running from textbook level to exam level."),
    ("Test and report", "Regular tests show what has stuck. Parents get a progress report."),
]

PLAN_TAIL = "Regular tests, with a progress report shared with parents"

# ---------------------------------------------------------------- courses
COURSES = {
    "class-9-physics": dict(
        name="Class 9 Physics", label="Class 9", board="scooter", classes=[9],
        one="Motion, force, gravitation, energy and sound, taught from the basics with plenty of numericals.",
        intro=[
            "Class 9 is the first year physics is taught with equations instead of descriptions alone. Students who "
            "learn to read a question, choose the right equation and keep track of units this year find Classes 10 "
            "and 11 far easier.",
            "SR Sir takes the five physics chapters of the Class 9 science book one at a time: the idea first, then "
            "worked examples on the board, then questions the student solves alone.",
        ],
        plan=["Each chapter starts from an everyday example before any formula is written",
              "Numericals are solved step by step, with units and signs checked every time",
              "A practice set follows each topic, from textbook level up to exam level",
              "Doubts are taken in class, so nothing is carried forward half-understood"],
        facts=[("Chapters", "Motion; Force and Laws of Motion; Gravitation; Work and Energy; Sound"),
               ("Boards", "CBSE, ICSE and state boards"),
               ("Mode", "Live online classes")],
        faqs=[("Is Class 9 too early for a separate physics teacher?",
               "Not if physics has started to feel like memorising. Class 9 introduces the equations of motion and "
               "Newton's laws, which return in Class 11 in a harder form. Learning them properly once saves "
               "relearning them later."),
              ("Does the course follow the school textbook?",
               "Yes. Classes follow the NCERT chapter order that CBSE schools use. If your school follows a "
               "different board, mention it when you book the demo.")],
    ),
    "class-10-physics": dict(
        name="Class 10 Physics", label="Class 10", board="parallel", classes=[10],
        one="Light, electricity and magnetism for the board exam, with the numericals that carry the marks.",
        intro=[
            "In Class 10 the physics part of the science paper comes from four chapters, and two of them, Light and "
            "Electricity, hold most of the numericals. Marks are lost less on concepts than on sign conventions, "
            "units and incomplete steps.",
            "SR Sir teaches each chapter the way the board paper tests it: definitions and diagrams first, then "
            "every standard type of numerical, then questions from previous years.",
        ],
        plan=["Ray diagrams and circuit diagrams are practised until they are quick and neat",
              "The sign convention for mirrors and lenses is drilled, since most errors start there",
              "Every standard numerical type in Light and Electricity is covered",
              "Previous years' board questions are solved chapter by chapter"],
        facts=[("Chapters", "Light: Reflection and Refraction; The Human Eye and the Colourful World; Electricity; "
                            "Magnetic Effects of Electric Current"),
               ("CBSE science paper", "80 marks theory and 20 marks internal assessment, shared across physics, "
                                      "chemistry and biology"),
               ("Mode", "Live online classes")],
        faqs=[("Which physics chapters carry the most marks in Class 10?",
               "Light and Electricity. Both are numerical-heavy, and both reward students who have practised the "
               "standard question types rather than only read the chapter."),
              ("Will this help with Class 11 later?",
               "Yes. Electricity and optics come back in Class 12, and the habit of setting out a numerical "
               "properly is what Class 11 mechanics depends on.")],
    ),
    "class-11-physics": dict(
        name="Class 11 Physics", label="Class 11", board="projectile", classes=[11],
        one="Mechanics, heat and waves from the ground up, with the maths taught alongside.",
        intro=[
            "Class 11 is the biggest jump in school physics. Vectors and calculus appear in the first month, and "
            "mechanics takes up more than half the year. Students who fall behind in Class 11 usually spend "
            "Class 12 catching up.",
            "SR Sir starts with the maths that physics needs, then builds mechanics in order, so each chapter "
            "stands on the one before it. The same classes serve school exams and lay the base for JEE and NEET.",
        ],
        plan=["The year opens with vectors, graphs and basic calculus, so the tools are ready before they are needed",
              "Mechanics is taught in sequence: kinematics, laws of motion, energy, rotation, gravitation",
              "Properties of matter, heat and thermodynamics, oscillations and waves follow",
              "Every topic ends with a practice set that runs from NCERT level to entrance level"],
        facts=[("Chapters", "14, from Units and Measurements to Waves"),
               ("Largest unit", "Mechanics, which fills the first half of the book"),
               ("Mode", "Live online classes")],
        faqs=[("My child scored well in Class 10 but is struggling with Class 11 physics. Is that normal?",
               "Very. Class 10 rewards memory; Class 11 asks the student to set up a problem from scratch using "
               "vectors and calculus. The fix is usually method, not more hours: draw the diagram, choose the axes, "
               "write the equation. That is what the classes drill."),
              ("Does this course cover JEE or NEET as well?",
               "It covers the school syllabus and builds the concepts that entrance exams rely on. Students aiming "
               "for IIT-JEE or NEET should look at those courses, which go further in problem difficulty.")],
    ),
    "class-12-physics": dict(
        name="Class 12 Physics", label="Class 12", board="capacitor", classes=[12],
        one="Electricity, magnetism, optics and modern physics, prepared for boards and entrance exams together.",
        intro=[
            "Class 12 physics is wide: fourteen chapters from electrostatics to semiconductors, with a board exam at "
            "the end and entrance exams around it. The chapters are less connected than in Class 11, which makes a "
            "steady schedule matter more than last-minute effort.",
            "SR Sir covers each chapter completely, including the derivations the board paper asks for and the "
            "numericals that entrance papers ask for.",
        ],
        plan=["Electrostatics and current electricity come first, since they carry the most marks",
              "Magnetism, electromagnetic induction and alternating current follow",
              "Optics and modern physics finish the syllabus, with time kept for revision",
              "Board-style derivations and numericals are practised in writing"],
        facts=[("Chapters", "14, from Electric Charges and Fields to Semiconductor Electronics"),
               ("CBSE board paper", "70 marks theory and 30 marks practical"),
               ("Mode", "Live online classes")],
        faqs=[("Can I join for Class 12 if I studied Class 11 somewhere else?",
               "Yes. Class 12 leans on a few Class 11 ideas, mainly vectors, energy and circular motion. Mention any "
               "weak areas at the demo so SR Sir knows where you stand."),
              ("Is Class 12 physics harder than Class 11?",
               "Most students find it easier to score in. There are more chapters, but each is shorter and more "
               "formula-driven than Class 11 mechanics.")],
    ),
    "iit-jee-physics": dict(
        name="IIT-JEE Physics", label="IIT-JEE", board="rolling", classes=[11, 12],
        one="JEE Main and Advanced physics from an IIT (ISM) Dhanbad graduate who has taught it since 2007.",
        intro=[
            "JEE physics is not a bigger syllabus than school physics. It is the same syllabus asked in a harder "
            "way: questions combine two or three chapters and expect the student to choose the method without "
            "being told.",
            "SR Sir has taught IIT-JEE physics since 2007, including at coaching institutes in Patna and Delhi. "
            "Classes go concept first, then problems that climb from JEE Main level to JEE Advanced level.",
        ],
        plan=["Concepts are built from first principles, so the student can handle a question never seen before",
              "Problem-solving in class moves from single-concept questions to mixed-chapter ones",
              "Practice sets after every topic are graded by difficulty",
              "Previous years' JEE Main and Advanced questions are worked into each chapter"],
        facts=[("JEE Main Paper 1", "75 questions: 25 each in physics, chemistry and maths"),
               ("Physics section", "20 multiple-choice and 5 numerical-value questions, 100 marks"),
               ("Marking", "+4 for a correct answer, −1 for a wrong one"),
               ("JEE Advanced", "Two papers of three hours each; the question pattern changes from year to year")],
        facts_note="Pattern for the current JEE Main cycle. Check the latest NTA information bulletin before the exam.",
        faqs=[("Which chapters matter most for JEE physics?",
               "Mechanics and electrodynamics together make up well over half of a typical paper, with optics and "
               "modern physics behind them. But JEE mixes chapters freely, so leaving any out is a risk."),
              ("Is one physics teacher enough, or do I need a full coaching institute?",
               "Physics is one of three subjects, so you will still need chemistry and maths covered. Many students "
               "join SR Sir for physics alone, either because it is their weakest subject or because they want it "
               "to be their strongest."),
              ("When should JEE preparation start?",
               "Most students start with Class 11. Starting in Class 9 or 10 through a foundation course makes "
               "Class 11 lighter, but it is not a requirement.")],
    ),
    "neet-physics": dict(
        name="NEET Physics", label="NEET", board="stretch", classes=[11, 12],
        one="Physics is where NEET ranks are decided. Classes aim at getting numericals right in about a minute each.",
        intro=[
            "For most NEET aspirants physics is the hardest of the three subjects and the one that separates ranks. "
            "The syllabus matches Class 11 and 12 NCERT, but the paper allows about a minute per question, so slow, "
            "careful solving is not enough.",
            "SR Sir teaches NEET physics with that clock in mind: the concept, the standard question types that "
            "come from it, and the shortest reliable way to solve each.",
        ],
        plan=["Each chapter is taught from NCERT, since NEET questions stay close to it",
              "Formula-based numericals are practised until the method is automatic",
              "Common traps from previous years' papers are pointed out chapter by chapter",
              "Practice sets are timed, to build speed along with accuracy"],
        facts=[("NEET (UG) paper", "180 questions, 720 marks, 3 hours"),
               ("Physics section", "45 questions, 180 marks"),
               ("Marking", "+4 for a correct answer, −1 for a wrong one")],
        facts_note="Pattern as currently in use. Check the latest NTA information bulletin before the exam.",
        faqs=[("I am good at biology but weak in physics. Can that be fixed in a year?",
               "Usually, yes. NEET physics repeats a limited set of question types. A student who learns those "
               "types chapter by chapter and practises them against the clock can lift the physics score a long "
               "way within a year."),
              ("Do NEET students need to study derivations?",
               "Not to reproduce them. But following a derivation once shows where a formula applies and where it "
               "does not, and that prevents the most common NEET mistake: the right formula in the wrong situation."),
              ("How much maths does NEET physics need?",
               "Basic algebra, trigonometry, graphs and a little calculus. These are taught at the start, so "
               "biology students are not left behind.")],
    ),
    "olympiad-physics": dict(
        name="Olympiad Physics (NSEP and INPhO)", label="Olympiad", board="rolling", classes=[11, 12],
        one="NSEP and INPhO physics: the Class 11 and 12 syllabus, taken to problems deeper than any school or entrance paper.",
        intro=[
            "The Physics Olympiad route starts with NSEP, a national exam held every November by the Indian Association "
            "of Physics Teachers. Students who clear it sit INPhO, and the best of them go on to train for the "
            "International Physics Olympiad. The syllabus is close to Class 11 and 12 physics, but the questions go "
            "further: they reward a student who can reason from first principles when no standard formula fits.",
            "SR Sir prepares students for NSEP and INPhO alongside their school or JEE work. The classes spend less "
            "time on drill and more on long, multi-step problems and on questions with more than one correct answer.",
        ],
        plan=["Class 11 and 12 physics is taken to Olympiad depth, starting with mechanics",
              "Multi-step problems are worked in full, with the reasoning written out line by line",
              "Questions with more than one correct option are practised, because NSEP sets them",
              "Previous years' NSEP and INPhO papers are solved and discussed"],
        facts=[("Stage 1: NSEP", "A two-hour objective paper conducted by IAPT each November"),
               ("NSEP paper", "48 single-answer questions (+3, −1) and 12 questions with one or more correct answers (+6, no negative): 216 marks"),
               ("Stage 2: INPhO", "A three-hour written paper conducted by HBCSE, usually at the end of January"),
               ("After INPhO", "A selection camp, then the team for the International Physics Olympiad"),
               ("Who can sit NSEP", "Students in Classes 10 to 12 who meet IAPT's age and eligibility rules"),
               ("Younger students", "Classes 9 and 10 can take NSEJS, the junior science exam, which includes physics")],
        facts_note="Figures are for the 2026-27 cycle. IAPT and HBCSE set the dates, eligibility and pattern each year, so check the current brochure before registering.",
        faqs=[("Is Olympiad preparation different from JEE preparation?",
               "The syllabus overlaps almost fully, so the two fit together. Olympiad questions are longer and less "
               "predictable: fewer formula-substitution problems and more reasoning. Students who prepare for the "
               "Olympiad usually find JEE Advanced physics easier afterwards."),
              ("When should a student start preparing for NSEP?",
               "Ideally at the start of Class 11, because the paper is in November and draws on both years' topics. "
               "A strong Class 10 student can begin with mechanics earlier."),
              ("How does a student register for NSEP?",
               "On the IAPT website during the enrolment window, which in 2026 ran from late August to mid-September. "
               "Students choose an exam centre while registering. Registration is done by the student or the school, "
               "not through this website.")],
    ),
    "board-exam-physics": dict(
        name="Board Exam Physics", label="Board exam", board="debroglie", classes=[12],
        one="Class 12 board physics: derivations, numericals and the written presentation that earns full marks.",
        intro=[
            "A board paper is marked step by step. Students who understand the physics still lose marks for a "
            "missing diagram, a skipped step or a wrong unit. Board preparation is as much about writing complete "
            "answers as about knowing the content.",
            "SR Sir prepares students for the Class 12 board exam with the full list of derivations, the standard "
            "numericals from each chapter and written practice from previous years' papers.",
        ],
        plan=["Every derivation in the syllabus is taught, then written out by the student",
              "Numericals are practised with full working, the way examiners expect",
              "Diagrams, graphs and definitions are revised chapter by chapter",
              "Previous years' board papers are solved against the clock"],
        facts=[("CBSE Class 12 physics", "70 marks theory and 30 marks practical"),
               ("Question types", "Multiple-choice, short answer, long answer, numericals and case-based questions"),
               ("Boards", "CBSE, ISC and state boards")],
        faqs=[("Is NCERT enough for the CBSE physics board exam?",
               "For content, almost entirely. What NCERT does not give is practice at writing answers to time. "
               "That comes from solving previous years' papers and sample papers."),
              ("Can board and entrance preparation run together?",
               "Yes, and they should. The syllabus is shared. Boards add written derivations; entrance exams add "
               "speed and harder problems.")],
    ),
    "state-cet": dict(
        name="State Entrance Exam Physics", label="State entrance", board="pendulum", classes=[11, 12],
        one="Physics for MHT-CET, KCET, CUET, TG EAPCET, WBJEE and GUJCET: the school syllabus, solved at exam speed.",
        intro=[
            "State entrance exams ask more direct questions than JEE, but give less time for each. A student who "
            "knows the textbook well and has practised against the clock does well in them.",
            "SR Sir teaches the Class 11 and 12 physics these papers are built on, then trains students to solve "
            "at exam speed.",
        ],
        plan=["The physics syllabus is covered chapter by chapter",
              "A formula sheet is built up as each chapter is finished",
              "Timed practice sets train speed, since these papers reward it",
              "Previous years' questions show which topics repeat"],
        facts=[],
        faqs=[],   # filled per city in build.py
    ),
    "foundation-physics": dict(
        name="Foundation Physics (Classes 8 to 10)", label="Foundation", board="drop", classes=[9, 10],
        one="An early start for Classes 8 to 10: school physics taught deeply enough to make JEE and NEET easier later.",
        intro=[
            "A foundation course is not about finishing Class 11 early. It is about learning Class 8 to 10 physics "
            "properly: why a formula works, how to set up a numerical, how to read a graph. Students with these "
            "habits settle into Class 11 quickly.",
            "SR Sir's foundation classes follow the school syllabus but ask more of the student than a school "
            "test does.",
        ],
        plan=["School topics are taught in more depth than the textbook goes",
              "Numerical problem-solving starts early and builds gradually",
              "The maths that physics needs, such as graphs, ratios and basic trigonometry, is practised alongside",
              "Questions are chosen to build reasoning, not just recall"],
        facts=[("For", "Students in Classes 8, 9 and 10"),
               ("Aim", "A strong base for IIT-JEE or NEET preparation in Class 11"),
               ("Mode", "Live online classes")],
        faqs=[("Will a foundation course overload a Class 8 or 9 student?",
               "It should not. The topics are the ones already in the school book. What changes is the depth of "
               "the questions, not the number of extra chapters."),
              ("Is foundation coaching necessary to crack JEE or NEET?",
               "No. Plenty of students start in Class 11 and do well. A foundation course simply makes the Class 11 "
               "jump smaller.")],
    ),
    "btech-physics": dict(
        name="B.Tech Engineering Physics", label="B.Tech", board="pendulum", classes=[],
        one="Help with first-year engineering physics for B.Tech students.",
        intro=[
            "First-year engineering physics moves fast and assumes Class 12 physics is solid. Students who relied "
            "on memory in school often find the first semester paper harder than expected.",
            "SR Sir also teaches physics to B.Tech students. Share your university's syllabus when you call, so "
            "he can tell you how he can help.",
        ],
        plan=[],
        facts=[("For", "First-year B.Tech and B.E. students"), ("Mode", "Live online classes")],
        faqs=[("Which universities' syllabus is covered?",
               "Engineering physics syllabi differ between universities. Send yours when you get in touch and "
               "SR Sir will tell you what he can cover.")],
    ),
}

COURSE_ORDER = ["class-9-physics", "class-10-physics", "class-11-physics", "class-12-physics",
                "iit-jee-physics", "neet-physics", "olympiad-physics", "board-exam-physics", "state-cet",
                "foundation-physics", "btech-physics"]

# ---------------------------------------------------------------- general FAQs (home + /faq/)
GENERAL_FAQS = [
    ("Are the classes online or at a centre?",
     "Online. SR Sir teaches live from Patna and students join from home on a phone, tablet or laptop. "
     "There is no centre to travel to in your city."),
    ("Who is SR Sir?",
     "SR Sir is S. Ranjan, a physics teacher who graduated from IIT (ISM) Dhanbad in 2006 and has taught "
     "physics since 2007, including at IIT-JEE coaching institutes in Patna and Delhi."),
    ("Which classes and exams does he teach?",
     "Physics for Classes 9 to 12, IIT-JEE (Main and Advanced), NEET, the Physics Olympiad (NSEP and INPhO) and "
     "board exams, a foundation course for Classes 8 to 10, and first-year B.Tech physics."),
    ("Can I see how he teaches before joining?",
     "Yes. Book a demo class by phone or WhatsApp, and watch his lessons on the YouTube channel any time."),
    ("What are the fees?",
     "Fees depend on the class and the course. Call or WhatsApp for the current fee and batch details."),
    ("How do parents know if the classes are working?",
     "Students take regular tests and parents receive a progress report."),
    ("What does a student need to attend?",
     "A phone, tablet or laptop with a steady internet connection, a notebook and a pen. Physics is learnt by "
     "writing, so students are expected to solve along."),
    ("How do I book a demo class?",
     "Call or WhatsApp the number on this page, or fill in the short form. Mention the student's class and "
     "target exam so the demo can be pitched at the right level."),
]


# ---------------------------------------------------------------- practice questions (answers checked; g = 10 m/s² unless stated)
# Each area page shows a different trio of these, so sibling pages carry different, useful content.
PRACTICE = {
    "class-9-physics": [
        ("A car moving at 20 m/s stops in 4 s with uniform braking. Find its retardation and stopping distance.", "5 m/s² and 40 m. Use v = u + at, then s = ut + ½at²."),
        ("A force of 12 N acts on a 3 kg trolley. What is its acceleration?", "4 m/s², from F = ma."),
        ("What is the weight of a 50 kg student on Earth?", "500 N, from W = mg."),
        ("A 2 kg ball is moving at 5 m/s. Find its kinetic energy.", "25 J, from ½mv²."),
        ("An echo is heard 2 s after a clap. Sound travels at 340 m/s. How far away is the wall?", "340 m. The sound goes there and back, so distance = (340 × 2) ÷ 2."),
        ("A boy lifts a 10 kg box through 2 m. How much work does he do against gravity?", "200 J, from mgh."),
        ("A sound wave has a frequency of 500 Hz and a wavelength of 0.68 m. Find its speed.", "340 m/s, from v = fλ."),
        ("A cyclist covers 600 m in 2 minutes. What is the average speed?", "5 m/s. Convert 2 minutes to 120 s first."),
    ],
    "class-10-physics": [
        ("An object is placed 30 cm in front of a concave mirror of focal length 10 cm. Where is the image?", "15 cm in front of the mirror, real and inverted. Use 1/v + 1/u = 1/f with u = −30 cm and f = −10 cm."),
        ("Find the power of a convex lens of focal length 50 cm.", "+2 D. Convert to metres: P = 1 ÷ 0.5."),
        ("A 12 V battery drives a current of 0.5 A through a bulb. What is the bulb's resistance?", "24 Ω, from R = V ÷ I."),
        ("Three 6 Ω resistors are joined in series. What is the total resistance?", "18 Ω. In series, resistances add."),
        ("Two 10 Ω resistors are joined in parallel. Find the equivalent resistance.", "5 Ω, from 1/R = 1/10 + 1/10."),
        ("A 100 W bulb runs for 10 hours. How many units of energy does it use?", "1 kWh, which is 0.1 kW × 10 h."),
        ("A 2 Ω resistor carries 3 A for 5 s. How much heat is produced?", "90 J, from H = I²Rt."),
        ("Light enters glass of refractive index 1.5 from air. What is its speed in the glass? (c = 3 × 10⁸ m/s)", "2 × 10⁸ m/s, from v = c ÷ n."),
    ],
    "class-11-physics": [
        ("A ball is thrown straight up at 20 m/s. How high does it rise, and how long is it in the air?", "20 m and 4 s. Use h = u² ÷ 2g and T = 2u ÷ g."),
        ("A 5 kg block on a frictionless table is pulled by a 20 N force at 60° to the horizontal. Find its acceleration.", "2 m/s². Only F cos 60° = 10 N acts along the table."),
        ("A block slides from rest down a smooth incline of height 5 m. What is its speed at the bottom?", "10 m/s, from v = √(2gh). The mass does not matter."),
        ("A car takes a flat circular turn of radius 50 m at 10 m/s. What centripetal acceleration does it need?", "2 m/s², from v² ÷ r."),
        ("A spring of constant 200 N/m is compressed by 0.1 m. How much energy does it store?", "1 J, from ½kx²."),
        ("Find the time period of a 1 kg mass on a spring of constant 100 N/m.", "About 0.63 s, from T = 2π√(m/k)."),
        ("A satellite orbits close to the Earth's surface. Taking R = 6400 km, find its orbital speed.", "8 km/s, from v = √(gR)."),
        ("An ideal gas at 300 K is heated at constant volume until its pressure doubles. What is its new temperature?", "600 K. At constant volume, pressure is proportional to absolute temperature."),
    ],
    "class-12-physics": [
        ("Charges of +2 μC and +3 μC are 30 cm apart in air. Find the force between them.", "0.6 N, repulsive, from F = kq₁q₂ ÷ r²."),
        ("A 10 μF capacitor is charged to 100 V. How much energy does it store?", "0.05 J, from ½CV²."),
        ("A cell of EMF 2 V and internal resistance 0.5 Ω is connected to a 3.5 Ω resistor. Find the current.", "0.5 A, from I = ε ÷ (R + r)."),
        ("A long straight wire carries 10 A. Find the magnetic field 5 cm from it.", "4 × 10⁻⁵ T, from B = μ₀I ÷ 2πr."),
        ("The flux through a 100-turn coil falls from 0.02 Wb to 0.01 Wb in 0.1 s. Find the induced EMF.", "10 V, from N × ΔΦ ÷ Δt."),
        ("In Young's experiment the slits are 1 mm apart, the screen is 1 m away and λ = 500 nm. Find the fringe width.", "0.5 mm, from β = λD ÷ d."),
        ("Light of photon energy 3 eV falls on a metal of work function 2 eV. What is the stopping potential?", "1 V, since eV₀ = hf − φ₀."),
        ("What is the energy of the photon emitted when a hydrogen electron drops from n = 2 to n = 1?", "10.2 eV, the difference between −3.4 eV and −13.6 eV."),
    ],
    "iit-jee-physics": [
        ("A block is projected up a rough incline (37°, μ = 0.5) at 10 m/s. How far up the incline does it travel?", "5 m. The deceleration is g(sin θ + μ cos θ) = 10 m/s²."),
        ("Blocks of 2 kg and 3 kg hang over a light frictionless pulley. Find the acceleration and the tension.", "2 m/s² and 24 N."),
        ("A uniform rod of length L is pivoted at one end and released from the horizontal. Find its angular acceleration at that instant.", "3g ÷ 2L, from torque mgL/2 and I = mL²/3."),
        ("A 1 kg ball moving at 4 m/s hits an identical ball at rest and sticks to it. How much kinetic energy is lost?", "4 J. Momentum gives a common speed of 2 m/s."),
        ("A capacitor charged to V is connected across an identical uncharged capacitor. What fraction of the stored energy is lost?", "Half."),
        ("A particle in SHM has amplitude A. At what displacement is its kinetic energy equal to its potential energy?", "x = A ÷ √2."),
        ("A ring and a solid disc of the same mass and radius roll down the same incline from rest. Which arrives first?", "The disc. Less of its energy goes into rotation."),
        ("An ideal monatomic gas expands adiabatically to 8 times its volume. By what factor does its temperature fall?", "4, since TV^(2/3) stays constant."),
    ],
    "neet-physics": [
        ("A stone dropped from a tower reaches the ground in 3 s. How tall is the tower?", "45 m, from ½gt²."),
        ("The kinetic energy of a body is doubled. By what factor does its momentum change?", "√2, since p = √(2mK)."),
        ("A wire of resistance 12 Ω is bent into a circle. What is the resistance between the ends of a diameter?", "3 Ω: two 6 Ω halves in parallel."),
        ("The length of a simple pendulum is made four times as long. What happens to its time period?", "It doubles, because T is proportional to √L."),
        ("A convex lens of focal length 20 cm forms a real image the same size as the object. How far away is the object?", "40 cm, which is 2f."),
        ("A particle has de Broglie wavelength λ. Its momentum is doubled. What is the new wavelength?", "λ ÷ 2."),
        ("At what temperature do the Celsius and Fahrenheit scales read the same?", "−40°."),
        ("Bulbs rated 100 W and 60 W for 220 V are joined in series across 220 V. Which glows brighter?", "The 60 W bulb. It has the higher resistance, and the same current flows through both."),
    ],
    "board-exam-physics": [
        ("State Gauss's law and use it to find the field of an infinitely long line charge.", "Key result: E = λ ÷ 2πε₀r, directed radially."),
        ("Derive the capacitance of a parallel-plate capacitor.", "Key result: C = ε₀A ÷ d."),
        ("State Kirchhoff's two laws. Which conservation law does each rest on?", "The junction law rests on conservation of charge, the loop law on conservation of energy."),
        ("Derive the force per unit length between two long parallel currents.", "Key result: F/L = μ₀I₁I₂ ÷ 2πd. Like currents attract."),
        ("State Lenz's law and show that it follows from conservation of energy.", "The induced current opposes the change in flux. If it helped the change, energy would appear from nothing."),
        ("Derive the lens maker's formula.", "Key result: 1/f = (n − 1)(1/R₁ − 1/R₂)."),
        ("Write Einstein's photoelectric equation and explain the threshold frequency.", "K_max = hf − φ₀. Below f₀ = φ₀ ÷ h no electrons are emitted, whatever the intensity."),
        ("Draw the circuit of a full-wave rectifier and explain how it works.", "Two diodes conduct on alternate half-cycles, so current flows through the load in one direction throughout."),
    ],
    "state-cet": [
        ("What is the electric field inside a charged conducting sphere?", "Zero."),
        ("Three 3 μF capacitors are joined in parallel. What is the total capacitance?", "9 μF."),
        ("A wire has resistance R. Its length is halved, with the same thickness. What is the new resistance?", "R ÷ 2."),
        ("A charged particle moves parallel to a magnetic field. What force acts on it?", "No force at all, since F = qvB sin θ and θ = 0."),
        ("What is the SI unit of magnetic flux?", "The weber (Wb)."),
        ("What is the impedance of a series LCR circuit at resonance?", "R. The two reactances cancel."),
        ("Which electromagnetic waves have the shortest wavelength?", "Gamma rays."),
        ("What is the ratio of the radii of the first and second Bohr orbits of hydrogen?", "1 : 4, since r is proportional to n²."),
    ],
}

# ---------------------------------------------------------------- study tips (two shown per area page, in rotation)
TIPS = {
    "class-9-physics": [
        "Write the given values with their units before touching a formula. Most Class 9 mistakes are unit mistakes.",
        "For every motion question, sketch a quick velocity-time graph. The slope is the acceleration and the area is the distance.",
        "Derive the three equations of motion once from the graph. They are much harder to forget that way.",
        "Say Newton's third law in full: the two forces act on different bodies. That phrase answers most 'give reason' questions.",
        "In energy problems, decide first whether height or speed is changing. That tells you which formula to use.",
        "In sound numericals, check whether the sound travels one way or there and back before using distance = speed × time.",
    ],
    "class-10-physics": [
        "Write the sign convention at the top of every mirror or lens numerical. For a real object, u is negative every time.",
        "Draw the ray diagram even when the question does not ask for one. It tells you whether your answer makes sense.",
        "Redraw each circuit neatly and mark which resistors share the same current and which share the same voltage.",
        "Convert watts to kilowatts and minutes to hours before finding energy in kWh.",
        "Practise the hand rules with your own hand, not by reading: right hand for field direction, left hand for force.",
        "In the board exam, write the formula, substitute with units, then give the answer. Each step carries marks.",
    ],
    "class-11-physics": [
        "Draw the free-body diagram before writing any equation. If the diagram is right, the equations write themselves.",
        "Choose axes along and perpendicular to the motion, especially on an incline. It halves the algebra.",
        "Before using a kinematic equation, ask whether the acceleration is constant. If not, use calculus or energy.",
        "Try the energy method first whenever a question asks for speed and does not ask for time.",
        "Keep one page of standard results for rotation: the moments of inertia and the rolling acceleration formula.",
        "Check every answer for units and for size. A car moving at 3000 m/s means a slip somewhere.",
    ],
    "class-12-physics": [
        "In electrostatics, decide first whether the question wants force and field, which are vectors, or potential and energy, which are not.",
        "In capacitor problems, note whether the battery stays connected. Connected keeps V fixed; disconnected keeps Q fixed.",
        "In Kirchhoff problems, mark current and loop directions on the diagram and never change them midway.",
        "Learn the field results for the wire, the loop and the solenoid as a set. Most questions use one of the three.",
        "Draw the ray diagram for every optics numerical and write the sign convention beside it.",
        "Modern physics is formula-based and scoring. Keep its formulas on one sheet and read it every week.",
    ],
    "iit-jee-physics": [
        "After solving a problem, ask what would change if one condition changed. JEE questions are often built that way.",
        "Do not time yourself while learning a chapter. Start timing only once the method is secure.",
        "Keep an error notebook. Write each mistake in one line and read the list before every test.",
        "In a mixed-chapter problem, list which principles apply before calculating: energy, momentum, torque or a constraint.",
        "Check limiting cases. If the answer misbehaves when an angle goes to zero or a mass becomes very large, it is wrong.",
        "Solve previous years' questions chapter by chapter first, and as full papers only in the final months.",
    ],
    "neet-physics": [
        "Read the NCERT examples and exercises line by line. A large share of NEET physics comes straight from them.",
        "Keep a formula sheet for each chapter and read it the night before every test.",
        "Practise in sets of 45 questions against a 45-minute clock, because that is the pace of the paper.",
        "Attempt the direct formula questions first. Come back to the long ones after a full pass.",
        "For every wrong answer in a test, note whether the cause was concept, calculation or reading. Fix the commonest cause first.",
        "Use units and dimensions to rule out options when a calculation looks long.",
    ],
    "board-exam-physics": [
        "Write each derivation out by hand, in full, at least three times. Reading it is not enough.",
        "Start every numerical with 'Given' and 'To find'. Marks are awarded for steps, and this makes them visible.",
        "Draw diagrams in pencil with a ruler and label every part. A neat diagram often earns a mark of its own.",
        "Solve the last five years' papers within the time limit, then mark them against the official marking scheme.",
        "Underline the final answer and write its unit. A missing unit loses easy marks.",
        "Revise definitions and laws word for word. One-mark questions reward exact wording.",
    ],
    "state-cet": [
        "Build a one-page formula sheet for each chapter. These papers reward recall more than long working.",
        "Practise with a timer from the first month. Speed is trained; it does not appear on exam day.",
        "Know the marking scheme of your paper. Where there is no negative marking, attempt every question; where there is, skip pure guesses.",
        "Solve previous years' papers of your own exam. Question styles repeat more than students expect.",
        "Learn to estimate. Rounding g to 10 and π² to 10 often gets you to the right option faster.",
        "Mark any question that takes more than a minute and move on. Return to it after a full pass.",
    ],
}

# extra course FAQs, so each area page can show a different pair
MORE_FAQS = {
    "class-9-physics": [("How much time should a Class 9 student give physics each week?",
                         "Three to four focused hours outside class is usually enough: one to revise the concept and the rest to solve problems.")],
    "class-10-physics": [("How should a Class 10 student revise physics before the boards?",
                          "Chapter by chapter: formulas first, then ray and circuit diagrams, then previous years' numericals against the clock.")],
    "class-11-physics": [("Which Class 11 chapters need the most time?",
                          "Laws of Motion, Work and Energy, and Rotational Motion. They are long, and almost every later chapter uses them.")],
    "class-12-physics": [("Which Class 12 chapters carry the most weight?",
                          "Electrostatics, current electricity, optics and modern physics together make up the larger part of both board and entrance papers.")],
    "iit-jee-physics": [("How many problems should a JEE aspirant solve in each chapter?",
                         "Enough to meet every standard type, usually sixty to a hundred, moving from single-concept questions to mixed ones. "
                         "How carefully mistakes are reviewed matters more than the count.")],
    "neet-physics": [("Which physics chapters are the most scoring for NEET?",
                      "Modern physics, semiconductors, current electricity and ray optics are formula-driven and appear every year. "
                      "Mechanics takes longer to master but carries the most questions.")],
    "board-exam-physics": [("How important are derivations in the board paper?",
                            "Very. Long-answer questions usually pair a derivation with a numerical, so knowing the full list protects a large share of the marks.")],
}

from overrides import apply_courses   # noqa: E402
apply_courses(COURSES, COURSE_ORDER, GENERAL_FAQS, BOARDS)
