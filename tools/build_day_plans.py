"""Builds quizdata/careers/day-plans.json: day-by-day exam plans for the StudyGarage jobs section.

Run: python3 build_day_plans.py OUT_PATH
Each plan is keyed by `id` and tied to a job by `jobId` (jobsCatalog.js). Every day lists tasks by slot;
a task may link a practice topic by its group and chapter as commonPractice.js names them.
"""
import json
import sys

M, R, G = "Maths", "Reasoning", "General awareness"
AP = "Andhra Pradesh general knowledge"


def q(group, chapter):
    return {"group": group, "chapter": chapter}


# ---------- AP Police SI prelims 2027 ----------
# Day 7, 14, 21, 28, 35 and 42 are weekly tests; the other 36 days of part 1 teach one topic per slot.
TEST_DAYS = [7, 14, 21, 28, 35, 42]

MATHS = [
    ("Number system: kinds of numbers and divisibility rules. Solve 25 questions", q(M, "Number system")),
    ("Number system: remainders and unit digits. Solve 25 questions", q(M, "Number system")),
    ("Simplification: order of operations (BODMAS), fractions and decimals. Solve 25 questions", q(M, "Number system")),
    ("Squares, cubes, square roots and quick approximation. Solve 25 questions", q(M, "Number system")),
    ("HCF and LCM, with word problems. Solve 25 questions", q(M, "Number system")),
    ("Percentage: the basics and fraction-to-percent conversions. Solve 25 questions", q(M, "Percentage")),
    ("Percentage in word problems: population, marks and spending. Solve 25 questions", q(M, "Percentage")),
    ("Ratio and proportion. Solve 25 questions", q(M, "Ratio and proportion")),
    ("Problems on ages. Solve 25 questions", q(M, "Ratio and proportion")),
    ("Averages. Solve 25 questions", q(M, "Averages")),
    ("Profit and loss. Solve 25 questions", q(M, "Profit, loss and discount")),
    ("Discount, marked price and successive discounts. Solve 25 questions", q(M, "Profit, loss and discount")),
    ("Simple interest. Solve 25 questions", q(M, "Interest")),
    ("Compound interest, and how it differs from simple interest. Solve 25 questions", q(M, "Interest")),
    ("Partnership. Solve 25 questions", q(M, "Ratio and proportion")),
    ("Mixtures and alligation. Solve 25 questions", q(M, "Ratio and proportion")),
    ("Time and work. Solve 25 questions", q(M, "Time and work")),
    ("Pipes and cisterns, and work and wages. Solve 25 questions", q(M, "Time and work")),
    ("Speed, time and distance, and average speed. Solve 25 questions", q(M, "Time and distance")),
    ("Trains and relative speed. Solve 25 questions", q(M, "Time and distance")),
    ("Boats and streams. Solve 25 questions", q(M, "Time and distance")),
    ("Clocks: angles between the hands, gaining and losing time. Solve 25 questions", q(M, "Clocks")),
    ("Calendars: odd days and finding the day of a date. Solve 25 questions", q(M, "Calendars")),
    ("Area and perimeter: triangles, rectangles, squares and other four-sided shapes. Solve 25 questions", q(M, "Mensuration")),
    ("Area and perimeter: circles, sectors and paths. Solve 25 questions", q(M, "Mensuration")),
    ("Volume and surface area: cube, cuboid and cylinder. Solve 25 questions", q(M, "Mensuration")),
    ("Volume and surface area: cone, sphere and hemisphere. Solve 25 questions", q(M, "Mensuration")),
    ("Data interpretation: tables and bar graphs. Solve 20 questions", q(M, "Data interpretation")),
    ("Number series: find the missing or wrong number. Solve 25 questions", q(R, "Series")),
    ("Mixed set: percentage, profit and interest. 30 questions in 30 minutes", q(M, "Percentage")),
    ("Mixed set: ratio, ages, averages and partnership. 30 questions in 30 minutes", q(M, "Averages")),
    ("Mixed set: work, pipes, speed, trains and boats. 30 questions in 30 minutes", q(M, "Time and work")),
    ("Mixed set: mensuration, clocks and calendars. 30 questions in 30 minutes", q(M, "Mensuration")),
    ("Write every formula on one page. Then solve 30 mixed questions", None),
    ("Speed set: 40 mixed arithmetic questions in 40 minutes", None),
    ("Speed set: 50 mixed arithmetic questions in 50 minutes", None),
]

REASONING = [
    ("Analogies with words, letters and numbers. Solve 20 questions", q(R, "Analogies")),
    ("Classification: find the odd one out. Solve 20 questions", q(R, "Classification")),
    ("Number series. Solve 20 questions", q(R, "Series")),
    ("Letter series and alphabet tests. Solve 20 questions", q(R, "Series")),
    ("Coding and decoding. Solve 20 questions", q(R, "Coding and decoding")),
    ("Blood relations. Solve 20 questions", q(R, "Blood relations")),
    ("Direction sense. Solve 20 questions", q(R, "Direction sense")),
    ("Order and ranking. Solve 20 questions", q(R, "Order and ranking")),
    ("Seating arrangement in a row and around a table. Solve 20 questions", q(R, "Seating arrangement")),
    ("Syllogisms. Solve 20 questions", q(R, "Drawing inferences")),
    ("Venn diagrams. Solve 20 questions", q(R, "Venn diagrams")),
    ("Statements and assumptions. Solve 20 questions", q(R, "Critical thinking")),
    ("Assertion and reason: is each statement true, and does the reason explain the assertion? Solve 20 questions", q(R, "Critical thinking")),
    ("Data sufficiency, round 2: is statement I, statement II or both needed? Solve 20 questions", q(R, "Data sufficiency")),
    ("Decision making and problem solving. Solve 20 questions", q(R, "Critical thinking")),
    ("Data sufficiency. Solve 20 questions", q(R, "Data sufficiency")),
    ("Similarities and differences between words. Solve 20 questions", q(R, "Classification")),
    ("Symbols and mathematical operations. Solve 20 questions", q(R, "Symbols and mathematical operations")),
    ("Figure series and the odd figure out. Solve 20 questions", None),
    ("Mirror images and water images. Solve 20 questions", q(R, "Space orientation")),
    ("Paper folding and cutting. Solve 20 questions", q(R, "Space orientation")),
    ("Embedded figures and counting figures. Solve 20 questions", None),
    ("Cubes and dice. Solve 20 questions", q(R, "Space orientation")),
    ("Spatial visualisation and visual memory. Solve 20 questions", q(R, "Space orientation")),
    ("Mixed set: analogies, odd one out and series. 25 questions in 25 minutes", q(R, "Analogies")),
    ("Mixed set: coding, blood relations, direction and ranking. 25 questions in 25 minutes", q(R, "Coding and decoding")),
    ("Mixed set: syllogisms, statements and decisions. 25 questions in 25 minutes", q(R, "Drawing inferences")),
    ("Mixed set: figures, mirror images, paper folding and dice. 20 questions in 20 minutes", q(R, "Space orientation")),
    ("Analysis and judgement: mixed puzzles. Solve 20 questions", q(R, "Critical thinking")),
    ("Timed set: 25 mixed questions in 25 minutes", None),
    ("Timed set: 30 mixed questions in 30 minutes", None),
    ("Your weakest reasoning type from the weekly tests. Solve 25 questions", None),
    ("Timed set: 30 mixed questions in 30 minutes", None),
    ("Your second weakest reasoning type. Solve 25 questions", None),
    ("Timed set: 35 mixed questions in 35 minutes", None),
    ("Timed set: 40 mixed questions in 40 minutes", None),
]

GS = [
    ("Polity: how the Constitution was made, the Preamble and its main features", q(G, "General polity")),
    ("Polity: Fundamental Rights, Directive Principles and Fundamental Duties", q(G, "General polity")),
    ("Polity: the President, Vice-President, Prime Minister and Parliament", q(G, "General polity")),
    ("Polity: the Governor, Chief Minister and state legislature", q(G, "General polity")),
    ("Polity: the Supreme Court, High Courts and the rest of the judiciary", q(G, "General polity")),
    ("Polity: Panchayati Raj and municipalities, the Election Commission, other constitutional bodies, key amendments and emergency provisions", q(G, "General polity")),
    ("History: the Indus Valley civilisation and the Vedic age", q(G, "History and culture")),
    ("History: Buddhism and Jainism, the Mauryas and the Guptas", q(G, "History and culture")),
    ("History: kingdoms of south India, the Delhi Sultanate and Vijayanagara", q(G, "History and culture")),
    ("History: the Mughals, the Marathas, and the Bhakti and Sufi movements", q(G, "History and culture")),
    ("History: the Europeans in India, British rule and the revolt of 1857", q(G, "History and culture")),
    ("History: social reform movements and the national movement up to 1919", q(G, "History and culture")),
    ("History: the national movement from 1919 to independence in 1947", q(G, "History and culture")),
    ("Indian culture: art, architecture, dance, music, festivals and languages", q(G, "History and culture")),
    ("Geography: the solar system, the Earth, latitudes and longitudes, and landforms", q(G, "Geography")),
    ("Geography: the atmosphere, climate and India's monsoon", q(G, "Geography")),
    ("Geography: India's mountains, plateaus, plains and coasts", q(G, "Geography")),
    ("Geography: India's rivers, soils and forests", q(G, "Geography")),
    ("Geography: agriculture, irrigation, minerals and energy", q(G, "Geography")),
    ("Geography: industries, transport, ports, population and the census", q(G, "Geography")),
    ("Economy: basic ideas, national income and GDP", q(G, "Economic scene")),
    ("Economy: planning, NITI Aayog and the 1991 reforms", q(G, "Economic scene")),
    ("Economy: money, banking, the RBI and inflation", q(G, "Economic scene")),
    ("Economy: the budget, taxes and GST, rural development and government schemes", q(G, "General policy")),
    ("Physics: motion, force, work, energy and units", q(G, "Scientific research")),
    ("Physics: heat, light, sound, electricity and magnetism", q(G, "Scientific research")),
    ("Chemistry: matter, atoms, the periodic table, and acids, bases and salts", q(G, "Scientific research")),
    ("Chemistry: metals and non-metals, carbon compounds and chemistry in daily life", q(G, "Scientific research")),
    ("Biology: the cell and the systems of the human body", q(G, "Scientific research")),
    ("Biology: nutrition, vitamins, diseases and plants", q(G, "Scientific research")),
    ("Environment: ecosystems, biodiversity, pollution and climate change", q(G, "Geography")),
    ("Science and technology: space, defence, computers and AI, and biotechnology", q(G, "Scientific research")),
    # Past papers (2018, 2023) give current affairs about a fifth of Paper II; AP is not in the syllabus and gets a few questions at most.
    ("Current affairs: reports, indexes and rankings of the last year, and where India and the states stand", None),
    ("Current affairs: summits, agreements, defence and space missions of the last year", None),
    ("AP extra (lower priority): Andhra history, the formation of the state, and AP geography and schemes", q(AP, "Geography of Andhra Pradesh")),
    ("International bodies (UN, IMF, World Bank, WTO), awards, books and important days", q(G, "General policy")),
]

NEWS_FOCUS = [
    "national news",
    "Andhra Pradesh news",
    "international news",
    "economy and banking",
    "science and technology",
    "sports, awards and appointments",
]

NEWS_MONTHS = ["Jan to Mar 2026", "Apr to Jun 2026", "Jul to Sep 2026", "Oct to Dec 2026", "Jan 2027 to today"]


def news(text):
    return {"slot": "news", "text": text}


def build_ap_police_si():
    days = []
    study_days = [d for d in range(1, 43) if d not in TEST_DAYS]
    assert len(study_days) == len(MATHS) == len(REASONING) == len(GS) == 36
    week = 0
    for d in range(1, 43):
        if d in TEST_DAYS:
            week += 1
            days.append({
                "day": d,
                "type": "test",
                "title": f"Week {week} test",
                "tasks": [
                    {"slot": "test", "minutes": 120,
                     "text": "Weekly test: 100 mixed questions in 2 hours, half arithmetic and reasoning, half general studies, from every topic so far",
                     "practice": True},
                    {"slot": "review", "minutes": 90,
                     "text": "Check every wrong answer. Write the question, why you got it wrong and the right method in your mistake book"},
                    news("Read the newspaper, then go over this week's current affairs notes"),
                ],
            })
            continue
        i = study_days.index(d)
        tasks = []
        for slot, (text, quiz) in (("maths", MATHS[i]), ("reasoning", REASONING[i]), ("gs", GS[i])):
            task = {"slot": slot, "text": text if slot != "gs" else text + ". Make a one-page note"}
            if quiz:
                task["quiz"] = quiz
            tasks.append(task)
        tasks.append(news(f"Read the newspaper and note 5 to 8 points. Today's focus: {NEWS_FOCUS[i % len(NEWS_FOCUS)]}"))
        # Spaced revision: notes from 1, 3, 7 and 14 days back, study days only.
        revise = [d - gap for gap in (1, 3, 7, 14) if d - gap >= 1 and d - gap not in TEST_DAYS]
        task = {"slot": "revise", "text": "Re-read your notes from earlier days, then solve 15 mixed questions"}
        if revise:
            task["revise"] = revise
        else:
            task["text"] = "Write down the topics you find hardest today, then solve 15 mixed questions"
        tasks.append(task)
        days.append({"day": d, "type": "study", "tasks": tasks})

    def mock(d, n, paper):
        what = "arithmetic and reasoning" if paper == "I" else "general studies"
        time = "10 AM to 1 PM" if paper == "I" else "2:30 PM to 5:30 PM"
        return {
            "day": d, "type": "mock", "title": f"Mock {n}, Paper {paper}",
            "tasks": [
                {"slot": "mock", "minutes": 180,
                 "text": f"Full Paper {paper}: 100 {what} questions in 3 hours, timed and without breaks. Sit it from {time}, the exam's own time",
                 "practice": True},
                {"slot": "review", "minutes": 60, "text": "Go through every wrong and skipped answer. Add them to your mistake book"},
            ],
        }

    second_round = [
        ("Second round, polity: re-read your polity notes, then 30 questions in 30 minutes", q(G, "General polity")),
        ("Second round, history and culture: re-read your notes, then 30 questions in 30 minutes", q(G, "History and culture")),
        ("Second round, geography and environment: re-read your notes, then 30 questions in 30 minutes", q(G, "Geography")),
        ("Second round, economy: re-read your notes, then 30 questions in 30 minutes", q(G, "Economic scene")),
        ("Second round, science and technology: re-read your notes, then 30 questions in 30 minutes", q(G, "Scientific research")),
    ]
    maths2 = [
        "Redo every arithmetic question you got wrong in Mock 1",
        "Your weakest arithmetic topic from the mistake book. Solve 30 questions",
        "Your second weakest arithmetic topic. Solve 30 questions",
        "Mixed set: 40 arithmetic questions in 40 minutes, then check them",
        "Mixed set: 40 arithmetic questions in 40 minutes, then check them",
    ]
    reasoning2 = [
        "Redo every reasoning question you got wrong in Mock 1",
        "Verbal reasoning: 25 questions in 25 minutes",
        "Non-verbal reasoning: 20 questions in 20 minutes",
        "Mixed reasoning: 30 questions in 30 minutes",
        "Mixed reasoning: 30 questions in 30 minutes",
    ]

    days.append(mock(43, 1, "I"))
    days.append(mock(44, 1, "II"))
    for k, d in enumerate(range(45, 50)):
        gs_text, gs_quiz = second_round[k]
        days.append({
            "day": d, "type": "study", "title": "Second round",
            "tasks": [
                {"slot": "maths", "text": maths2[k]},
                {"slot": "reasoning", "text": reasoning2[k]},
                {"slot": "gs", "text": gs_text, "quiz": gs_quiz},
                news(f"Revise your current affairs notes for {NEWS_MONTHS[k]}"),
                {"slot": "revise", "text": "Read your mistake book and solve 15 mixed questions"},
            ],
        })
    days.append(mock(50, 2, "I"))
    days.append(mock(51, 2, "II"))
    days.append({
        "day": 52, "type": "study", "title": "Fix Mock 2",
        "tasks": [
            {"slot": "maths", "text": "Redo every arithmetic question you got wrong in Mock 2, then 20 similar questions"},
            {"slot": "reasoning", "text": "Redo every reasoning question you got wrong in Mock 2, then 20 similar questions"},
            {"slot": "gs", "text": "Relearn the general studies topics where Mock 2 went worst. Update your one-page notes"},
            news("Read the newspaper and note 5 to 8 points, Andhra Pradesh news first"),
            {"slot": "revise", "text": "Read your mistake book from the start"},
        ],
    })
    days.append({
        "day": 53, "type": "study", "title": "Weak topics",
        "tasks": [
            {"slot": "maths", "text": "Your three weakest arithmetic topics: 15 questions each"},
            {"slot": "reasoning", "text": "Your two weakest reasoning types: 15 questions each"},
            {"slot": "gs", "text": "AP extra: re-read your Andhra history and geography notes, then 20 questions", "quiz": q(AP, "Geography of Andhra Pradesh")},
            news("Read the newspaper and note 5 to 8 points"),
            {"slot": "revise", "text": "Re-read your polity and history one-page notes"},
        ],
    })
    days.append({
        "day": 54, "type": "study", "title": "Current affairs round-up",
        "tasks": [
            {"slot": "maths", "text": "Read your formula page, then 30 mixed questions in 30 minutes"},
            {"slot": "reasoning", "text": "Mixed reasoning: 30 questions in 30 minutes"},
            {"slot": "gs", "text": "Current affairs round-up: national and Andhra Pradesh events of the last year, then 50 questions", "minutes": 105},
            {"slot": "revise", "text": "Re-read your geography, economy and science one-page notes"},
        ],
    })
    days.append({
        "day": 55, "type": "mock", "title": "Exam-day rehearsal",
        "note": "This is the only day longer than 4 hours. Pick a holiday for it.",
        "tasks": [
            {"slot": "mock", "minutes": 180, "text": "Rehearsal, Paper I: 100 arithmetic and reasoning questions from 10 AM to 1 PM", "practice": True},
            {"slot": "break", "minutes": 90, "text": "Lunch and rest, just like the exam day break"},
            {"slot": "mock2", "minutes": 180, "text": "Rehearsal, Paper II: 100 general studies questions from 2:30 PM to 5:30 PM", "practice": True},
        ],
    })
    days.append({
        "day": 56, "type": "study", "title": "Review the rehearsal",
        "tasks": [
            {"slot": "maths", "text": "Review every wrong answer in rehearsal Paper I, arithmetic part"},
            {"slot": "reasoning", "text": "Review every wrong answer in rehearsal Paper I, reasoning part"},
            {"slot": "gs", "text": "Review every wrong answer in rehearsal Paper II and relearn those facts"},
            news("Read the newspaper and note 5 to 8 points"),
            {"slot": "revise", "text": "Add the mistakes to your mistake book"},
        ],
    })
    days.append({
        "day": 57, "type": "study", "title": "Last practice",
        "tasks": [
            {"slot": "maths", "text": "Speed set: 50 mixed arithmetic questions in 50 minutes"},
            {"slot": "reasoning", "text": "Speed set: 40 mixed reasoning questions in 40 minutes"},
            {"slot": "gs", "text": "Re-read your polity, history and culture one-page notes"},
            news("Read the newspaper and note 5 to 8 points"),
            {"slot": "revise", "text": "Read your mistake book"},
        ],
    })
    days.append({
        "day": 58, "type": "study", "title": "Last practice",
        "tasks": [
            {"slot": "maths", "text": "Read your formula page and solve 30 easy questions to keep your speed"},
            {"slot": "reasoning", "text": "20 mixed reasoning questions in 20 minutes"},
            {"slot": "gs", "text": "Re-read your geography, economy, science and AP one-page notes"},
            news("Read the newspaper and your last month's current affairs notes"),
            {"slot": "revise", "text": "Read your mistake book"},
        ],
    })
    days.append({
        "day": 59, "type": "light", "title": "Light revision",
        "tasks": [
            {"slot": "revise", "minutes": 120, "text": "Light revision: one-page notes and formula page only. No new topics"},
            {"slot": "ready", "minutes": 30, "text": "Download your hall ticket, check the exam centre route and the reporting time"},
        ],
    })
    days.append({
        "day": 60, "type": "light", "title": "Rest and get ready",
        "tasks": [
            {"slot": "revise", "minutes": 60, "text": "Read only your mistake book and formula page"},
            {"slot": "ready", "minutes": 30, "text": "Pack your hall ticket, photo ID, pens and water. Sleep early"},
        ],
    })
    assert [d["day"] for d in days] == list(range(1, 61))

    return {
        "id": "ap-police-si-2027",
        "jobId": "ap-police",
        "name": "AP Police SI prelims: 60-day plan",
        "short": "60-day plan",
        "examDate": "2027-02-28",
        "examName": "AP Police SI prelims, 28 Feb 2027",
        "hours": 4,
        "intro": "A day-by-day plan for the SI preliminary test. Every day has 4 hours of work. Tick each task when you finish it, and the app keeps your progress on this phone.",
        "howTo": [
            "Pick your start day. Day 1 is the day you start.",
            "Days 1 to 42: learn every topic once, with a test at the end of each week.",
            "Days 43 to 52: two full mocks and a second round of general studies.",
            "Days 53 to 60: weak topics, an exam-day rehearsal and light revision.",
            "Keep a mistake book: every wrong answer, why you missed it and the right method.",
            "Missed a day? Do it next, and keep going. You do not have to start again.",
        ],
        "slots": [
            {"id": "maths", "name": "Arithmetic", "minutes": 60, "icon": "calculator"},
            {"id": "reasoning", "name": "Reasoning", "minutes": 45, "icon": "extension-puzzle"},
            {"id": "gs", "name": "General studies", "minutes": 75, "icon": "library"},
            {"id": "news", "name": "Current affairs", "minutes": 30, "icon": "newspaper"},
            {"id": "revise", "name": "Revision", "minutes": 30, "icon": "refresh"},
            {"id": "test", "name": "Weekly test", "minutes": 120, "icon": "document-text"},
            {"id": "mock", "name": "Mock test", "minutes": 180, "icon": "timer"},
            {"id": "mock2", "name": "Mock test", "minutes": 180, "icon": "timer"},
            {"id": "review", "name": "Check mistakes", "minutes": 60, "icon": "search"},
            {"id": "break", "name": "Break", "minutes": 90, "icon": "cafe"},
            {"id": "ready", "name": "Get ready", "minutes": 30, "icon": "checkmark-done"},
        ],
        "phases": [
            {"from": 1, "to": 42, "name": "Learn every topic"},
            {"from": 43, "to": 52, "name": "Mocks and second round"},
            {"from": 53, "to": 60, "name": "Weak topics and final revision"},
        ],
        "days": days,
        "facts": [
            {"text": "378 SI posts: 253 SI (Civil), 116 Reserve SI (AR) and 9 SI in the SPF (men only)", "status": "confirmed"},
            {"text": "Applications closed on 16 Dec 2026 at 5 PM", "status": "confirmed"},
            {"text": "Prelims on 28 Feb 2027: Paper I from 10 AM to 1 PM, Paper II from 2:30 PM to 5:30 PM", "status": "confirmed"},
            {"text": "Paper I is arithmetic and reasoning (SSC standard), Paper II is general studies (degree standard): 100 questions, 100 marks and 3 hours each", "status": "confirmed"},
            {"text": "Pass each paper with at least 40% (OC and EWS), 35% (BC) or 30% (SC and ST). Prelims marks do not count in the final selection", "status": "confirmed"},
            {"text": "Questions are in English, Telugu and Urdu. Answer on the OMR sheet with a blue or black ball point pen", "status": "confirmed"},
            {"text": "The notification does not mention negative marking, and the 2023 paper said there were no negative marks", "status": "reported"},
            {"text": "The syllabus has no Andhra Pradesh section. Past papers asked only a few AP questions, inside history and current affairs", "status": "confirmed"},
        ],
        "source": {
            "label": "SLPRB notification, 16 Sep 2026, and press note, 26 Nov 2026",
            "url": "https://slprb.ap.gov.in",
            "note": "Pattern, pass marks and physical tests are from the notification (Rc.No.81/SLPRB/Rect.1/2026). Posts and exam dates are from the press note.",
        },
        "extras": [
            {"title": "Physical tests", "icon": "walk", "rows": [
                "The running and jumping tests come after the prelims. Start training now, outside your 4 study hours.",
                "Train 30 to 45 minutes, 5 days a week: easy runs, short sprints, long jump practice and body-weight exercises. Rest 2 days.",
                "Run a timed 1600 m every two weeks to see your progress. Add a little each week, not a lot.",
                "SI (Civil): run 1600 m (men 8 min, women 10 min 30 s) and pass one of 100 m (men 15 s, women 18 s) or long jump (men 3.80 m, women 2.75 m).",
                "Reserve SI must pass all three events. Ex-servicemen have their own limits: see the notification.",
                "New to exercise? See a doctor first. If something hurts, stop and rest.",
            ]},
            {"title": "On exam day", "icon": "flag", "rows": [
                "Both papers are on the same day, with a break between them. Eat light and carry water if it is allowed.",
                "You have about 1 minute 48 seconds for each question. Answer your strongest section first and come back to hard questions.",
                "Match each answer to the right question number on the answer sheet.",
                "The 2023 paper had no negative marks. Unless your question paper says otherwise, answer every question.",
            ]},
        ],
    }


# ---------- AP Police Constable prelims 2027 ----------
# One paper of 200 questions. The 2023 paper had about: English 30, arithmetic 25, reasoning 20, science 30,
# history 30, geography 15, polity 15, economy 12 and current affairs 22. Topics reuse the SI plan's texts,
# so their translations carry over; only English and the Constable-specific lines are new.
E = "English"
PC_TEST_DAYS = [7, 14, 21, 28]
PC_MATHS = [MATHS[i] for i in (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 18, 19, 21, 22, 23, 24, 25, 26, 33)]
PC_REASONING = [REASONING[i] for i in (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 16, 17, 18, 19, 20, 22, 24, 25, 26, 27, 28, 29)]
# GS: science and history first in weight, as in the 2023 paper; subjects take turns so no week is one subject.
_gs = {
    "science": [GS[i] for i in (24, 25, 26, 27, 28, 29)],
    "history": [GS[i] for i in (6, 7, 8, 9, 10, 11, 12, 13)],
    "polity": [GS[i] for i in (0, 1, 2, 4, 5)],
    "geography": [GS[i] for i in (16, 17, 18)],
    "other": [GS[i] for i in (20, 23, 32, 34)],
}
PC_GS = []
while any(_gs.values()):
    for key in _gs:
        if _gs[key]:
            PC_GS.append(_gs[key].pop(0))
ENGLISH = [
    ("English: synonyms and antonyms. Solve 20 questions", q(E, "Correct English")),
    ("English: spelling and one-word substitution. Solve 20 questions", q(E, "Correct English")),
    ("English: articles and prepositions. Solve 20 questions", q(E, "Correct English")),
    ("English: tenses and subject-verb agreement. Solve 20 questions", q(E, "Correct English")),
    ("English: active and passive voice. Solve 20 questions", q(E, "Correct English")),
    ("English: direct and indirect speech. Solve 20 questions", q(E, "Correct English")),
    ("English: spot the error and improve the sentence. Solve 20 questions", q(E, "Correct English")),
    ("English: jumbled sentences. Solve 15 questions", q(E, "Correct English")),
    ("English: clauses, phrases and kinds of sentences. Solve 20 questions", q(E, "Correct English")),
    ("English: idioms and phrases. Solve 20 questions", q(E, "Correct English")),
    ("English: reading comprehension. Read 2 passages and answer their questions", q(E, "Comprehension")),
    ("English: fill in the blanks with the right word. Solve 20 questions", q(E, "Correct English")),
    ("English: mixed set, 30 questions in 20 minutes", q(E, "Correct English")),
]


def build_ap_police_pc():
    days = []
    study_days = [d for d in range(1, 31) if d not in PC_TEST_DAYS]
    assert len(study_days) == len(PC_MATHS) == len(PC_REASONING) == len(PC_GS) == 26
    week = 0
    for d in range(1, 31):
        if d in PC_TEST_DAYS:
            week += 1
            days.append({
                "day": d, "type": "test", "title": f"Week {week} test",
                "tasks": [
                    {"slot": "test", "minutes": 120,
                     "text": "Weekly test: 100 mixed questions in 90 minutes from every topic so far, English included",
                     "practice": True},
                    {"slot": "review", "minutes": 90,
                     "text": "Check every wrong answer. Write the question, why you got it wrong and the right method in your mistake book"},
                    news("Read the newspaper, then go over this week's current affairs notes"),
                ],
            })
            continue
        i = study_days.index(d)
        tasks = []
        for slot, (text, quiz) in (("maths", PC_MATHS[i]), ("reasoning", PC_REASONING[i]), ("gs", PC_GS[i]), ("english", ENGLISH[i % len(ENGLISH)])):
            task = {"slot": slot, "text": text if slot != "gs" else text + ". Make a one-page note"}
            if quiz:
                task["quiz"] = quiz
            tasks.append(task)
        tasks.append(news(f"Read the newspaper and note 5 to 8 points. Today's focus: {NEWS_FOCUS[i % len(NEWS_FOCUS)]}"))
        days.append({"day": d, "type": "study", "tasks": tasks})

    def mock(d, n):
        return {
            "day": d, "type": "mock", "title": f"Mock {n}",
            "tasks": [
                {"slot": "mock", "minutes": 180,
                 "text": "Full paper: 200 questions in 3 hours, timed and without breaks. Sit it from 10 AM to 1 PM, the exam's own time",
                 "practice": True},
                {"slot": "review", "minutes": 60, "text": "Go through every wrong and skipped answer. Add them to your mistake book"},
            ],
        }

    def round2(d, gs_text, gs_quiz, english, news_text):
        return {
            "day": d, "type": "study", "title": "Second round",
            "tasks": [
                {"slot": "maths", "text": "Your weakest arithmetic topic from the mistake book. Solve 30 questions"},
                {"slot": "reasoning", "text": "Mixed reasoning: 30 questions in 30 minutes"},
                {"slot": "gs", "text": gs_text, "quiz": gs_quiz},
                {"slot": "english", "text": english, "quiz": q(E, "Correct English")},
                news(news_text),
            ],
        }

    days.append(mock(31, 1))
    days.append(round2(32, "Second round, history and culture: re-read your notes, then 30 questions in 30 minutes", q(G, "History and culture"),
                       "English: mixed set, 30 questions in 20 minutes", f"Revise your current affairs notes for {NEWS_MONTHS[2]}"))
    days.append(round2(33, "Second round, science and technology: re-read your notes, then 30 questions in 30 minutes", q(G, "Scientific research"),
                       "English: spot the error and improve the sentence. Solve 20 questions", f"Revise your current affairs notes for {NEWS_MONTHS[3]}"))
    days.append(mock(34, 2))
    days.append(round2(35, "Second round, polity: re-read your polity notes, then 30 questions in 30 minutes", q(G, "General polity"),
                       "English: reading comprehension. Read 2 passages and answer their questions", f"Revise your current affairs notes for {NEWS_MONTHS[4]}"))
    days.append({
        "day": 36, "type": "study", "title": "Current affairs round-up",
        "tasks": [
            {"slot": "maths", "text": "Read your formula page, then 30 mixed questions in 30 minutes"},
            {"slot": "reasoning", "text": "Mixed reasoning: 30 questions in 30 minutes"},
            {"slot": "gs", "text": "Current affairs round-up: national and Andhra Pradesh events of the last year, then 50 questions", "minutes": 105},
            {"slot": "english", "text": "English: mixed set, 30 questions in 20 minutes", "quiz": q(E, "Correct English")},
        ],
    })
    days.append(mock(37, 3))
    days.append({
        "day": 38, "type": "study", "title": "Last practice",
        "tasks": [
            {"slot": "maths", "text": "Read your formula page and solve 30 easy questions to keep your speed"},
            {"slot": "reasoning", "text": "20 mixed reasoning questions in 20 minutes"},
            {"slot": "gs", "text": "Re-read your polity, history and culture one-page notes"},
            {"slot": "english", "text": "English: mixed set, 30 questions in 20 minutes", "quiz": q(E, "Correct English")},
            news("Read the newspaper and your last month's current affairs notes"),
        ],
    })
    days.append({
        "day": 39, "type": "light", "title": "Light revision",
        "tasks": [
            {"slot": "revise", "minutes": 120, "text": "Light revision: one-page notes and formula page only. No new topics"},
            {"slot": "ready", "minutes": 30, "text": "Download your hall ticket, check the exam centre route and the reporting time"},
        ],
    })
    days.append({
        "day": 40, "type": "light", "title": "Rest and get ready",
        "tasks": [
            {"slot": "revise", "minutes": 60, "text": "Read only your mistake book and formula page"},
            {"slot": "ready", "minutes": 30, "text": "Pack your hall ticket, photo ID, pens and water. Sleep early"},
        ],
    })
    assert [d["day"] for d in days] == list(range(1, 41))

    return {
        "id": "ap-police-pc-2027",
        "jobId": "ap-police",
        "name": "AP Police Constable prelims: 40-day plan",
        "short": "Constable 40-day plan",
        "examDate": "2027-01-31",
        "examName": "AP Police Constable prelims, 31 Jan 2027",
        "hours": 4,
        "intro": "A day-by-day plan for the Constable preliminary test. Every day has about 4 hours of work. Tick each task when you finish it, and the app keeps your progress on this phone.",
        "howTo": [
            "Pick your start day. Day 1 is the day you start.",
            "Days 1 to 30: learn every topic once, with a test at the end of each week.",
            "Days 31 to 38: three full mocks, a second round and a current affairs round-up.",
            "Days 39 and 40: light revision and rest.",
            "Keep a mistake book: every wrong answer, why you missed it and the right method.",
            "Missed a day? Do it next, and keep going. You do not have to start again.",
        ],
        "slots": [
            {"id": "maths", "name": "Arithmetic", "minutes": 45, "icon": "calculator"},
            {"id": "reasoning", "name": "Reasoning", "minutes": 30, "icon": "extension-puzzle"},
            {"id": "gs", "name": "General studies", "minutes": 75, "icon": "library"},
            {"id": "english", "name": "English", "minutes": 30, "icon": "language"},
            {"id": "news", "name": "Current affairs", "minutes": 30, "icon": "newspaper"},
            {"id": "revise", "name": "Revision", "minutes": 30, "icon": "refresh"},
            {"id": "test", "name": "Weekly test", "minutes": 120, "icon": "document-text"},
            {"id": "mock", "name": "Mock test", "minutes": 180, "icon": "timer"},
            {"id": "review", "name": "Check mistakes", "minutes": 60, "icon": "search"},
            {"id": "ready", "name": "Get ready", "minutes": 30, "icon": "checkmark-done"},
        ],
        "phases": [
            {"from": 1, "to": 30, "name": "Learn every topic"},
            {"from": 31, "to": 38, "name": "Mocks and second round"},
            {"from": 39, "to": 40, "name": "Final revision"},
        ],
        "days": days,
        "facts": [
            {"text": "Prelims on 31 Jan 2027, 10 AM to 1 PM, as reported from the board's press note of 26 Nov 2026", "status": "reported"},
            {"text": "One paper: 200 questions, 200 marks, 3 hours, Intermediate standard. English, arithmetic, reasoning, general science, history and culture, geography, polity, economy and current events", "status": "confirmed"},
            {"text": "Pass with at least 40% (OC and EWS), 35% (BC) or 30% (SC and ST). Prelims marks do not count in the final selection", "status": "confirmed"},
            {"text": "Questions are in English, Telugu and Urdu. The English section stays in English in every version", "status": "confirmed"},
            {"text": "The notification gives no penalty for wrong answers: a right answer gets full marks and a blank gets zero", "status": "confirmed"},
            {"text": "Exam dates can change. Check slprb.ap.gov.in before your last week", "status": "check"},
        ],
        "source": {
            "label": "SLPRB Constable notification, 16 Sep 2026",
            "url": "https://siddiq3.github.io/Api/apsi/constable-notification-2026.pdf",
            "note": "Pattern, pass marks and physical tests are from the notification (Rc.No.91/SLPRB/Rect.2/2026). The exam date is from news reports of the 26 Nov 2026 press note, so check it on slprb.ap.gov.in.",
        },
        "extras": [
            {"title": "Physical tests", "icon": "walk", "rows": [
                "The running and jumping tests come after the prelims. Start training now, outside your 4 study hours.",
                "Train 30 to 45 minutes, 5 days a week: easy runs, short sprints, long jump practice and body-weight exercises. Rest 2 days.",
                "Run a timed 1600 m every two weeks to see your progress. Add a little each week, not a lot.",
                "Constable (Civil): run 1600 m (men 8 min, women 10 min 30 s) and pass one of 100 m (men 15 s, women 18 s) or long jump (men 3.80 m, women 2.75 m).",
                "Constable (AR) must pass all three events. Ex-servicemen have their own limits: see the notification.",
                "New to exercise? See a doctor first. If something hurts, stop and rest.",
            ]},
            {"title": "On exam day", "icon": "flag", "rows": [
                "One paper: 200 questions in 3 hours, so less than a minute each. Answer your strongest sections first and come back to hard questions.",
                "Match each answer to the right question number on the answer sheet.",
                "There is no penalty for wrong answers, so answer every question.",
            ]},
        ],
    }


def plan_texts(plan):
    """Every text a student reads in a plan, in order, once each."""
    out = []
    def add(x):
        if isinstance(x, str) and x not in out:
            out.append(x)
    for key in ("name", "short", "examName", "intro"):
        add(plan[key])
    for x in plan["howTo"]:
        add(x)
    for x in plan["slots"]:
        add(x["name"])
    for x in plan["phases"]:
        add(x["name"])
    for d in plan["days"]:
        add(d.get("title"))
        add(d.get("note"))
        for t in d["tasks"]:
            add(t["text"])
    for f in plan["facts"]:
        add(f["text"])
    add(plan["source"]["label"])
    add(plan["source"]["note"])
    for e in plan.get("extras", []):
        add(e["title"])
        for r in e["rows"]:
            add(r)
    return out


def main():
    out = sys.argv[1]
    plans = [build_ap_police_si(), build_ap_police_pc()]
    # Translations: tools/day_plans_i18n.json maps each English text to its translation, per language.
    # The app shows the translation when the student's language has one, and English otherwise.
    import os
    i18n_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "day_plans_i18n.json")
    with open(i18n_path, encoding="utf-8") as f:
        i18n = json.load(f)
    for plan in plans:
        texts = plan_texts(plan)
        plan["i18n"] = {}
        for lang, table in i18n.items():
            missing = [t for t in texts if t not in table]
            if missing:
                print(f"{plan['id']} {lang}: {len(missing)} texts not translated, e.g. {missing[0]!r}")
            plan["i18n"][lang] = {t: table[t] for t in texts if t in table}
    data = {"schema": 1, "checked": "21 Dec 2026", "plans": plans}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("wrote", out, sum(len(p["days"]) for p in data["plans"]), "days")


if __name__ == "__main__":
    main()
