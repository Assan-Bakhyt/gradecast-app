"""All interface texts in three languages: Russian, Kazakh, English.

Every language block has exactly the same keys (tests/test_i18n.py checks it).
To add a language, copy one block, translate the values and add the code
to LANGUAGES and HTML_LANG.
"""

LANGUAGES = ["en", "ru", "kz"]          # order of the switch in the header
DEFAULT_LANG = "ru"
HTML_LANG = {"ru": "ru", "kz": "kk", "en": "en"}   # value for <html lang="...">
DECIMAL_SEP = {"ru": ",", "kz": ",", "en": "."}

TEXTS = {
    # =====================================================================
    "ru": {
        "app_title": "Прогноз оценки",
        "lang_label": "Язык",
        "theme": {"to_dark": "Включить тёмную тему", "to_light": "Включить светлую тему"},
        # ---------- questions: label, help, options (feature value -> text) ----------
        "questions": {
            "sex": {"label": "Пол", "options": {"M": "Парень", "F": "Девушка"}},
            "age": {"label": "Сколько тебе лет?", "unit": "лет"},
            "address": {"label": "Где ты живёшь?", "options": {"U": "В городе", "R": "В селе"}},
            "traveltime": {
                "label": "Сколько времени уходит на дорогу до учёбы?",
                "options": {1: "До 15 мин", 2: "15–30 мин", 3: "30–60 мин", 4: "Больше 1 ч"},
            },
            "famsize": {
                "label": "Сколько человек в семье?",
                "options": {"LE3": "3 и меньше", "GT3": "Больше 3"},
            },
            "Pstatus": {"label": "Родители живут вместе?", "options": {"T": "Да", "A": "Нет"}},
            "Medu": {
                "label": "Образование мамы",
                "options": {0: "Нет", 1: "1–4 класса", 2: "5–9 классов", 3: "Среднее", 4: "Высшее"},
            },
            "Fedu": {
                "label": "Образование папы",
                "options": {0: "Нет", 1: "1–4 класса", 2: "5–9 классов", 3: "Среднее", 4: "Высшее"},
            },
            "famrel": {"label": "Какие отношения в семье?", "low": "очень плохие", "high": "отличные"},
            "studytime": {
                "label": "Сколько часов в неделю учишься вне занятий?",
                "options": {1: "Меньше 2 ч", 2: "2–5 ч", 3: "5–10 ч", 4: "Больше 10 ч"},
            },
            "failures": {
                "label": "Сколько раз заваливал(а) предметы раньше?",
                "help": "Провал — когда предмет не сдан и его пришлось пересдавать.",
                "options": {0: "Ни разу", 1: "1 раз", 2: "2 раза", 3: "3 и больше"},
            },
            "absences": {
                "label": "Сколько занятий пропустил(а) в этом году?",
                "help": "Примерно — точное число не обязательно.",
                "unit": "пропусков",
            },
            "higher": {"label": "Планируешь получать высшее образование?",
                       "options": {"yes": "Да", "no": "Нет"}},
            "paid": {
                "label": "Ходишь на платные доп. занятия по предмету?",
                "help": "Репетитор или платные курсы по этому предмету.",
                "options": {"yes": "Да", "no": "Нет"},
            },
            "famsup": {"label": "Помогает ли семья с учёбой?", "options": {"yes": "Да", "no": "Нет"}},
            "freetime": {"label": "Сколько у тебя свободного времени после учёбы?",
                         "low": "очень мало", "high": "очень много"},
            "goout": {"label": "Как часто гуляешь с друзьями?", "low": "очень редко", "high": "очень часто"},
            "health": {"label": "Как ты оцениваешь своё здоровье?", "low": "очень плохое", "high": "отличное"},
            "internet": {"label": "Есть интернет дома?", "options": {"yes": "Да", "no": "Нет"}},
            "activities": {"label": "Ходишь в кружки или секции?", "options": {"yes": "Да", "no": "Нет"}},
            "romantic": {"label": "Ты в отношениях?", "options": {"yes": "Да", "no": "Нет"}},
            "G1": {"label": "Оценка за 1-й период",
                   "help": "Промежуточная оценка по 20-балльной шкале.", "unit": "из 20"},
            "G2": {"label": "Оценка за 2-й период",
                   "help": "Промежуточная оценка по 20-балльной шкале.", "unit": "из 20"},
        },
        # ---------- short names for the "what affects" bars ----------
        "contrib": {
            "sex": "Пол", "age": "Возраст", "address": "Где живёшь", "traveltime": "Дорога до учёбы",
            "famsize": "Размер семьи", "Pstatus": "Родители живут вместе",
            "parent_edu": "Образование родителей", "famrel": "Отношения в семье",
            "studytime": "Учёба вне занятий", "failures": "Провалы по предметам",
            "absences_log": "Пропуски", "higher": "Планы на вуз", "paid": "Платные доп. занятия",
            "famsup": "Помощь семьи с учёбой", "freetime": "Свободное время",
            "goout": "Прогулки с друзьями", "health": "Здоровье", "internet": "Интернет дома",
            "activities": "Кружки и секции", "romantic": "В отношениях",
            "G1": "Оценка за 1-й период", "G2": "Оценка за 2-й период",
        },
        "parent_edu_detail": "мама: {mother}, папа: {father}",
        "scale_detail": "{value} из 5",
        "age_detail": "{value} лет",
        "absences_detail": "{value}",
        "grade_detail": "{value} из 20",
        "model_names": {
            "no_grades": "Линейная регрессия без оценок за периоды",
            "with_grades": "Линейная регрессия с оценками за 1-й и 2-й периоды",
        },
        # ---------- header ----------
        "nav": {"quiz": "Пройти опрос", "how": "Как это работает", "about": "О модели",
                "exit": "Выйти", "edit": "Изменить ответы"},
        # ---------- home ----------
        "home": {
            "chip": "Модель машинного обучения · учебный проект",
            "title": "Узнай свою оценку заранее",
            "lead": "Ответь на простые вопросы о себе, семье и учёбе — модель покажет, "
                    "какую итоговую оценку из 20 ты, скорее всего, получишь, и что сильнее "
                    "всего на неё влияет.",
            "start": "Узнать свою оценку",
            "how_button": "Как это работает",
            "checks": ["5 коротких шагов", "Около 3 минут", "Ответы не сохраняются"],
            "example_title": "Так выглядит результат",
            "example_tag": "пример",
            "example_pass": "Скорее всего, сдашь.",
            "example_fail": "Скорее всего, не сдашь.",
            "example_reason": "Больше всего {direction} ответ «{label}: {detail}».",
            "example_up": "помогает",
            "example_down": "мешает",
            "example_button": "Пройти опрос",
            "pass_mark_label": "10 — порог сдачи",
            "how_title": "Как это работает",
            "how_steps": [
                ("Отвечаешь на вопросы",
                 "О себе, семье, учёбе и свободном времени. Кликаешь варианты — "
                 "печатать почти не нужно."),
                ("Модель считает",
                 "Она обучена на ответах реальных студентов и их итоговых оценках "
                 "и знает, насколько каждый ответ в среднем повышает или понижает оценку."),
                ("Видишь оценку и советы",
                 "Примерную оценку из 20, что на неё влияет и что можно изменить, "
                 "чтобы её поднять."),
            ],
            "model_title": "Что учитывает модель",
            "model_cards": [
                ("О тебе", "Пол, возраст, город или село, сколько времени уходит на дорогу."),
                ("Семья", "Размер семьи, живут ли родители вместе, их образование, "
                          "отношения дома."),
                ("Учёба", "Сколько учишься, сколько было провалов, пропуски, планы на вуз."),
                ("Свободное время", "Отдых, встречи с друзьями, кружки, здоровье, "
                                    "интернет дома."),
            ],
            "footer": "Учебный проект курса Introduction to Machine Learning, команда 3D. "
                      "Данные: UCI Student Performance.",
        },
        "disclaimer_home": "Это <b>примерная оценка</b>, а не приговор и не гарантия. Модель "
                           "обучена на данных других студентов и ошибается в среднем на "
                           "{mae} балла. Твоя реальная оценка зависит от тебя.",
        # ---------- quiz ----------
        "quiz": {
            "steps": {
                "about": ("О себе", "Расскажи немного о себе", "Начнём с простого."),
                "family": ("Семья", "Немного о семье",
                           "Модель учитывает, в какой обстановке ты учишься."),
                "study": ("Учёба", "Как у тебя с учёбой?", "Это влияет на прогноз сильнее всего."),
                "free": ("Свободное время", "Как проводишь свободное время?",
                         "Отдых, друзья, здоровье."),
                "grades": ("Оценки", "Оценки за этот год",
                           "Если знаешь оценки за 1-й и 2-й периоды, прогноз будет намного "
                           "точнее. Если нет — просто нажми «Пропустить»."),
            },
            "step_of": "Шаг {n} из {total}",
            "back": "Назад",
            "next": "Далее",
            "skip": "Пропустить",
            "finish": "Узнать оценку",
            "required": "Ответь на этот вопрос",
            "missing_step": "Ответь на отмеченные вопросы, чтобы перейти дальше.",
            "both_grades": "Укажи обе оценки или нажми «Пропустить».",
            "honest_title": "Отвечай честно",
            "honest_text": "Здесь нет правильных ответов. Чем точнее ответы, тем точнее прогноз.",
            "why_title": "Зачем эти вопросы?",
            "why_text": "Модель училась на ответах реальных студентов и знает, как каждый "
                        "ответ связан с итоговой оценкой.",
            "privacy": "Ответы нигде не сохраняются и используются только для прогноза.",
        },
        # ---------- result ----------
        "result": {
            "title": "Твоя примерная итоговая оценка",
            "of_20": "из 20",
            "range": "Скорее всего, от {low} до {high}",
            "range_help": "Модель ошибается в среднем на {mae} балла на студентах, которых она "
                          "не видела при обучении. Поэтому мы показываем диапазон.",
            "bands": {
                "fail": "Скорее всего, не сдашь",
                "satisfactory": "Скорее всего, сдашь — «удовлетворительно»",
                "good": "Скорее всего, сдашь — «хорошо»",
                "excellent": "Скорее всего, сдашь — «отлично»",
            },
            "zones": ["0–9 не сдал", "10–11", "12–13", "14–15", "16–20 отлично"],
            "pass_fail": "Порог сдачи — 10 баллов. Твой прогноз ниже него. Посмотри, что тянет "
                         "оценку вниз: часть этого можно изменить.",
            "pass_close": "Порог сдачи — 10 баллов. Твой прогноз выше него, но запас небольшой: "
                          "нижняя граница диапазона ниже порога.",
            "pass_safe": "Порог сдачи — 10 баллов. Твой прогноз выше него с хорошим запасом.",
            "model_with": "Прогноз учитывает твои оценки за 1-й и 2-й периоды.",
            "model_without": "Прогноз без оценок за периоды — он менее точный. Чтобы уточнить, "
                             "добавь оценки на шаге «Оценки».",
            "effects_title": "Что сильнее всего влияет на твою оценку",
            "effects_note": "в баллах, по сравнению со средним студентом",
            "whatif_title": "Что если?",
            "whatif_lead": "Поменяй ответ и посмотри, как изменится прогноз.",
            "whatif_study": "Часов учёбы в неделю",
            "whatif_goout": "Как часто гуляешь с друзьями (1–5)",
            "whatif_new": "Новый прогноз",
            "whatif_same": "как сейчас",
            "whatif_delta": "{value} балла",
            "warn_title": "Это прогноз, а не приговор",
            "warn_text": "Модель находит закономерности в данных других студентов и не знает "
                         "тебя лично. Она может ошибаться, а влияние факторов — это связь, а не "
                         "обязательно причина. Итоговая оценка зависит от тебя.",
            "edit": "Изменить ответы",
            "home": "На главную",
            "expert_title": "Для специалистов",
            "expert_caption": "Модель, данные, метрики качества",
            "expert_used": "Сработала модель: **{name}**.",
            "expert_data": "Данные: UCI Student Performance (Cortez & Silva, 2008), курс "
                           "португальского языка, {n} студентов после очистки (убраны 15 "
                           "студентов с пропущенной итоговой оценкой).",
            "expert_split": "Обучение и тест: {n_train} и {n_test} студентов (80/20, "
                            "random_state=42). Метрики ниже — на тестовой выборке, которую "
                            "модель не видела.",
            "expert_model": "Модель: StandardScaler + LinearRegression (scikit-learn {version}). "
                            "Без оценок — {k1} признаков, с оценками — {k2}.",
            "expert_contrib": "Вклад признака = коэффициент × (значение − среднее по обучающей "
                              "выборке) / стандартное отклонение. Для линейной модели это "
                              "совпадает со значениями SHAP.",
            "expert_cols": ["Модель", "MAE", "RMSE", "R²", "CV R² (5 фолдов)"],
            "expert_rows": {"no_grades": "Без оценок G1/G2", "with_grades": "С оценками G1/G2"},
        },
    },
    # =====================================================================
    "kz": {
        "app_title": "Баға болжамы",
        "lang_label": "Тіл",
        "theme": {"to_dark": "Қараңғы тақырыпты қосу", "to_light": "Жарық тақырыпты қосу"},
        "questions": {
            "sex": {"label": "Жынысың", "options": {"M": "Жігіт", "F": "Қыз"}},
            "age": {"label": "Нешеге келдің?", "unit": "жас"},
            "address": {"label": "Қайда тұрасың?", "options": {"U": "Қалада", "R": "Ауылда"}},
            "traveltime": {
                "label": "Оқуға жол қанша уақыт алады?",
                "options": {1: "15 минутқа дейін", 2: "15–30 мин", 3: "30–60 мин",
                            4: "1 сағаттан көп"},
            },
            "famsize": {
                "label": "Отбасыңда қанша адам бар?",
                "options": {"LE3": "3 немесе одан аз", "GT3": "3-тен көп"},
            },
            "Pstatus": {"label": "Ата-анаң бірге тұра ма?", "options": {"T": "Иә", "A": "Жоқ"}},
            "Medu": {
                "label": "Анаңның білімі",
                "options": {0: "Жоқ", 1: "1–4 сынып", 2: "5–9 сынып", 3: "Орта", 4: "Жоғары"},
            },
            "Fedu": {
                "label": "Әкеңнің білімі",
                "options": {0: "Жоқ", 1: "1–4 сынып", 2: "5–9 сынып", 3: "Орта", 4: "Жоғары"},
            },
            "famrel": {"label": "Отбасыңдағы қарым-қатынас қандай?",
                       "low": "өте нашар", "high": "өте жақсы"},
            "studytime": {
                "label": "Сабақтан тыс аптасына қанша сағат оқисың?",
                "options": {1: "2 сағаттан аз", 2: "2–5 сағ", 3: "5–10 сағ", 4: "10 сағаттан көп"},
            },
            "failures": {
                "label": "Бұрын пәннен неше рет құладың?",
                "help": "Құлау — пән тапсырылмай, оны қайта тапсыруға тура келгенде.",
                "options": {0: "Ешқашан", 1: "1 рет", 2: "2 рет", 3: "3 және одан көп"},
            },
            "absences": {
                "label": "Биыл неше сабақ жібердің?",
                "help": "Шамамен — нақты сан міндетті емес.",
                "unit": "сабақ",
            },
            "higher": {"label": "Жоғары білім алуды жоспарлайсың ба?",
                       "options": {"yes": "Иә", "no": "Жоқ"}},
            "paid": {
                "label": "Пән бойынша ақылы қосымша сабаққа барасың ба?",
                "help": "Осы пән бойынша репетитор немесе ақылы курстар.",
                "options": {"yes": "Иә", "no": "Жоқ"},
            },
            "famsup": {"label": "Отбасың оқуыңа көмектесе ме?", "options": {"yes": "Иә", "no": "Жоқ"}},
            "freetime": {"label": "Сабақтан кейін бос уақытың қаншалықты көп?",
                         "low": "өте аз", "high": "өте көп"},
            "goout": {"label": "Достарыңмен қаншалықты жиі серуендейсің?",
                      "low": "өте сирек", "high": "өте жиі"},
            "health": {"label": "Денсаулығыңды қалай бағалайсың?", "low": "өте нашар", "high": "өте жақсы"},
            "internet": {"label": "Үйде интернет бар ма?", "options": {"yes": "Иә", "no": "Жоқ"}},
            "activities": {"label": "Үйірмелерге немесе секцияларға барасың ба?",
                           "options": {"yes": "Иә", "no": "Жоқ"}},
            "romantic": {"label": "Біреумен кездесіп жүрсің бе?", "options": {"yes": "Иә", "no": "Жоқ"}},
            "G1": {"label": "1-кезеңдегі баға",
                   "help": "20 балдық шкаладағы аралық баға.", "unit": "/ 20"},
            "G2": {"label": "2-кезеңдегі баға",
                   "help": "20 балдық шкаладағы аралық баға.", "unit": "/ 20"},
        },
        "contrib": {
            "sex": "Жынысы", "age": "Жасы", "address": "Тұратын жері", "traveltime": "Оқуға жол",
            "famsize": "Отбасы мөлшері", "Pstatus": "Ата-ана бірге тұрады",
            "parent_edu": "Ата-ананың білімі", "famrel": "Отбасындағы қарым-қатынас",
            "studytime": "Сабақтан тыс оқу", "failures": "Пәннен құлау",
            "absences_log": "Жіберген сабақтар", "higher": "ЖОО жоспары",
            "paid": "Ақылы қосымша сабақтар", "famsup": "Отбасының көмегі",
            "freetime": "Бос уақыт", "goout": "Достармен серуен", "health": "Денсаулық",
            "internet": "Үйдегі интернет", "activities": "Үйірмелер мен секциялар",
            "romantic": "Қарым-қатынас", "G1": "1-кезеңдегі баға", "G2": "2-кезеңдегі баға",
        },
        "parent_edu_detail": "анасы: {mother}, әкесі: {father}",
        "scale_detail": "{value} / 5",
        "age_detail": "{value} жас",
        "absences_detail": "{value}",
        "grade_detail": "{value} / 20",
        "model_names": {
            "no_grades": "Кезеңдік бағаларсыз сызықтық регрессия",
            "with_grades": "1- және 2-кезең бағаларымен сызықтық регрессия",
        },
        "nav": {"quiz": "Сауалнамадан өту", "how": "Бұл қалай жұмыс істейді", "about": "Модель туралы",
                "exit": "Шығу", "edit": "Жауаптарды өзгерту"},
        "home": {
            "chip": "Машиналық оқыту моделі · оқу жобасы",
            "title": "Бағаңды алдын ала біл",
            "lead": "Өзің, отбасың және оқуың туралы қарапайым сұрақтарға жауап бер — модель "
                    "20 балдан қандай қорытынды баға алуың ықтимал екенін және оған не көбірек "
                    "әсер ететінін көрсетеді.",
            "start": "Бағамды білу",
            "how_button": "Бұл қалай жұмыс істейді",
            "checks": ["5 қысқа қадам", "Шамамен 3 минут", "Жауаптар сақталмайды"],
            "example_title": "Нәтиже осылай көрінеді",
            "example_tag": "мысал",
            "example_pass": "Тапсыруың ықтимал.",
            "example_fail": "Тапсырмауың ықтимал.",
            "example_reason": "Ең көп {direction}: «{label}: {detail}» жауабы.",
            "example_up": "көмектесетіні",
            "example_down": "кедергі келтіретіні",
            "example_button": "Сауалнамадан өту",
            "pass_mark_label": "10 — өту шегі",
            "how_title": "Бұл қалай жұмыс істейді",
            "how_steps": [
                ("Сұрақтарға жауап бересің",
                 "Өзің, отбасың, оқуың және бос уақытың туралы. Нұсқаларды басасың — "
                 "жазу қажет емес дерлік."),
                ("Модель есептейді",
                 "Ол нақты студенттердің жауаптары мен қорытынды бағаларында оқытылған және "
                 "әр жауап бағаны орта есеппен қаншаға көтеретінін не төмендететінін біледі."),
                ("Бағаңды және кеңестерді көресің",
                 "20 балдан шамамен алатын бағаң, оған не әсер ететіні және оны көтеру үшін "
                 "нені өзгертуге болатыны."),
            ],
            "model_title": "Модель нені ескереді",
            "model_cards": [
                ("Өзің туралы", "Жынысың, жасың, қалада не ауылда тұратының, жолға кететін уақыт."),
                ("Отбасы", "Отбасы мөлшері, ата-ананың бірге тұруы, олардың білімі, үйдегі "
                           "қарым-қатынас."),
                ("Оқу", "Қанша оқитының, неше рет құлағаның, жіберген сабақтар, ЖОО жоспарлары."),
                ("Бос уақыт", "Демалыс, достармен кездесу, үйірмелер, денсаулық, үйдегі интернет."),
            ],
            "footer": "Introduction to Machine Learning курсының оқу жобасы, 3D командасы. "
                      "Деректер: UCI Student Performance.",
        },
        "disclaimer_home": "Бұл — <b>шамамен алынған баға</b>, үкім де, кепілдік те емес. Модель "
                           "басқа студенттердің деректерінде оқытылған және орта есеппен {mae} "
                           "балға қателеседі. Нақты бағаң өзіңе байланысты.",
        "quiz": {
            "steps": {
                "about": ("Өзім туралы", "Өзің туралы аздап айтып бер", "Қарапайымнан бастайық."),
                "family": ("Отбасы", "Отбасың туралы аздап",
                           "Модель қандай ортада оқитыныңды ескереді."),
                "study": ("Оқу", "Оқуың қалай?", "Бұл болжамға ең көп әсер етеді."),
                "free": ("Бос уақыт", "Бос уақытыңды қалай өткізесің?", "Демалыс, достар, денсаулық."),
                "grades": ("Бағалар", "Биылғы бағалар",
                           "1- және 2-кезеңдегі бағаларыңды білсең, болжам әлдеқайда дәл болады. "
                           "Білмесең — «Өткізіп жіберу» батырмасын бас."),
            },
            "step_of": "{total} қадамның {n}-сі",
            "back": "Артқа",
            "next": "Әрі қарай",
            "skip": "Өткізіп жіберу",
            "finish": "Бағамды білу",
            "required": "Бұл сұраққа жауап бер",
            "missing_step": "Әрі өту үшін белгіленген сұрақтарға жауап бер.",
            "both_grades": "Екі бағаны да көрсет немесе «Өткізіп жіберу» батырмасын бас.",
            "honest_title": "Шынайы жауап бер",
            "honest_text": "Мұнда дұрыс не бұрыс жауап жоқ. Жауаптар неғұрлым дәл болса, болжам "
                           "соғұрлым дәл болады.",
            "why_title": "Бұл сұрақтар не үшін?",
            "why_text": "Модель нақты студенттердің жауаптарынан үйренді және әр жауаптың "
                        "қорытынды бағамен қалай байланысты екенін біледі.",
            "privacy": "Жауаптар еш жерде сақталмайды және тек болжам үшін қолданылады.",
        },
        "result": {
            "title": "Қорытынды бағаңның болжамы",
            "of_20": "/ 20",
            "range": "Ықтимал аралық: {low}–{high}",
            "range_help": "Модель оқу кезінде көрмеген студенттерде орта есеппен {mae} балға "
                          "қателеседі. Сондықтан аралықты көрсетеміз.",
            "bands": {
                "fail": "Тапсырмауың ықтимал",
                "satisfactory": "Тапсыруың ықтимал — «қанағаттанарлық»",
                "good": "Тапсыруың ықтимал — «жақсы»",
                "excellent": "Тапсыруың ықтимал — «өте жақсы»",
            },
            "zones": ["0–9 өтпеді", "10–11", "12–13", "14–15", "16–20 өте жақсы"],
            "pass_fail": "Өту шегі — 10 балл. Болжамың одан төмен. Бағаны не төмендетіп тұрғанына "
                         "қара: оның бір бөлігін өзгертуге болады.",
            "pass_close": "Өту шегі — 10 балл. Болжамың одан жоғары, бірақ қор аз: аралықтың "
                          "төменгі шегі өту шегінен төмен.",
            "pass_safe": "Өту шегі — 10 балл. Болжамың одан жақсы қормен жоғары.",
            "model_with": "Болжам 1- және 2-кезеңдегі бағаларыңды ескереді.",
            "model_without": "Болжам кезеңдік бағаларсыз жасалды, сондықтан дәлдігі төменірек. "
                             "Нақтылау үшін «Бағалар» қадамында бағаларыңды қос.",
            "effects_title": "Бағаңа не көбірек әсер етеді",
            "effects_note": "балмен, орташа студентпен салыстырғанда",
            "whatif_title": "Ал егер?",
            "whatif_lead": "Жауабыңды өзгертіп, болжамның қалай өзгеретінін көр.",
            "whatif_study": "Аптасына оқу сағаттары",
            "whatif_goout": "Достарыңмен қаншалықты жиі серуендейсің (1–5)",
            "whatif_new": "Жаңа болжам",
            "whatif_same": "қазіргідей",
            "whatif_delta": "{value} балл",
            "warn_title": "Бұл — болжам, үкім емес",
            "warn_text": "Модель басқа студенттердің деректеріндегі заңдылықтарды табады және сені "
                         "жеке танымайды. Ол қателесуі мүмкін, ал факторлардың әсері — себеп емес, "
                         "байланыс қана. Қорытынды бағаң өзіңе байланысты.",
            "edit": "Жауаптарды өзгерту",
            "home": "Басты бетке",
            "expert_title": "Мамандар үшін",
            "expert_caption": "Модель, деректер, сапа метрикалары",
            "expert_used": "Қолданылған модель: **{name}**.",
            "expert_data": "Деректер: UCI Student Performance (Cortez & Silva, 2008), португал тілі "
                           "курсы, тазалаудан кейін {n} студент (қорытынды бағасы жоқ 15 студент "
                           "алынып тасталды).",
            "expert_split": "Оқыту және тест: {n_train} және {n_test} студент (80/20, "
                            "random_state=42). Төмендегі метрикалар модель көрмеген тест "
                            "жиынында есептелді.",
            "expert_model": "Модель: StandardScaler + LinearRegression (scikit-learn {version}). "
                            "Бағаларсыз — {k1} белгі, бағалармен — {k2}.",
            "expert_contrib": "Белгінің үлесі = коэффициент × (мән − оқыту жиынындағы орташа) / "
                              "стандартты ауытқу. Сызықтық модель үшін бұл SHAP мәндерімен "
                              "сәйкес келеді.",
            "expert_cols": ["Модель", "MAE", "RMSE", "R²", "CV R² (5 фолд)"],
            "expert_rows": {"no_grades": "G1/G2 бағаларсыз", "with_grades": "G1/G2 бағаларымен"},
        },
    },
    # =====================================================================
    "en": {
        "app_title": "Grade Forecast",
        "lang_label": "Language",
        "theme": {"to_dark": "Switch to dark theme", "to_light": "Switch to light theme"},
        "questions": {
            "sex": {"label": "Gender", "options": {"M": "Boy", "F": "Girl"}},
            "age": {"label": "How old are you?", "unit": "years"},
            "address": {"label": "Where do you live?", "options": {"U": "In a town", "R": "In a village"}},
            "traveltime": {
                "label": "How long is your trip to school?",
                "options": {1: "Under 15 min", 2: "15–30 min", 3: "30–60 min", 4: "Over 1 h"},
            },
            "famsize": {
                "label": "How many people are in your family?",
                "options": {"LE3": "3 or fewer", "GT3": "More than 3"},
            },
            "Pstatus": {"label": "Do your parents live together?", "options": {"T": "Yes", "A": "No"}},
            "Medu": {
                "label": "Mother's education",
                "options": {0: "None", 1: "Grades 1–4", 2: "Grades 5–9", 3: "Secondary", 4: "Higher"},
            },
            "Fedu": {
                "label": "Father's education",
                "options": {0: "None", 1: "Grades 1–4", 2: "Grades 5–9", 3: "Secondary", 4: "Higher"},
            },
            "famrel": {"label": "How are relations in your family?", "low": "very bad", "high": "excellent"},
            "studytime": {
                "label": "How many hours a week do you study outside class?",
                "options": {1: "Under 2 h", 2: "2–5 h", 3: "5–10 h", 4: "Over 10 h"},
            },
            "failures": {
                "label": "How many times have you failed a subject before?",
                "help": "A failure is when you did not pass a subject and had to retake it.",
                "options": {0: "Never", 1: "Once", 2: "Twice", 3: "3 or more"},
            },
            "absences": {
                "label": "How many classes did you miss this year?",
                "help": "Roughly — an exact number is not needed.",
                "unit": "classes",
            },
            "higher": {"label": "Do you plan to go to university?", "options": {"yes": "Yes", "no": "No"}},
            "paid": {
                "label": "Do you take paid extra classes in the subject?",
                "help": "A tutor or paid courses in this subject.",
                "options": {"yes": "Yes", "no": "No"},
            },
            "famsup": {"label": "Does your family help you with studying?",
                       "options": {"yes": "Yes", "no": "No"}},
            "freetime": {"label": "How much free time do you have after school?",
                         "low": "very little", "high": "a lot"},
            "goout": {"label": "How often do you go out with friends?",
                      "low": "very rarely", "high": "very often"},
            "health": {"label": "How would you rate your health?", "low": "very bad", "high": "excellent"},
            "internet": {"label": "Do you have internet at home?", "options": {"yes": "Yes", "no": "No"}},
            "activities": {"label": "Do you go to clubs or sports?", "options": {"yes": "Yes", "no": "No"}},
            "romantic": {"label": "Are you in a relationship?", "options": {"yes": "Yes", "no": "No"}},
            "G1": {"label": "Grade for period 1", "help": "Interim grade on the 0–20 scale.",
                   "unit": "of 20"},
            "G2": {"label": "Grade for period 2", "help": "Interim grade on the 0–20 scale.",
                   "unit": "of 20"},
        },
        "contrib": {
            "sex": "Gender", "age": "Age", "address": "Where you live", "traveltime": "Trip to school",
            "famsize": "Family size", "Pstatus": "Parents live together",
            "parent_edu": "Parents' education", "famrel": "Family relations",
            "studytime": "Study outside class", "failures": "Failed subjects",
            "absences_log": "Absences", "higher": "University plans", "paid": "Paid extra classes",
            "famsup": "Family help with study", "freetime": "Free time",
            "goout": "Going out with friends", "health": "Health", "internet": "Internet at home",
            "activities": "Clubs and sports", "romantic": "Relationship",
            "G1": "Grade for period 1", "G2": "Grade for period 2",
        },
        "parent_edu_detail": "mother: {mother}, father: {father}",
        "scale_detail": "{value} of 5",
        "age_detail": "{value} years",
        "absences_detail": "{value}",
        "grade_detail": "{value} of 20",
        "model_names": {
            "no_grades": "Linear regression without period grades",
            "with_grades": "Linear regression with period 1 and 2 grades",
        },
        "nav": {"quiz": "Take the quiz", "how": "How it works", "about": "About the model",
                "exit": "Exit", "edit": "Edit answers"},
        "home": {
            "chip": "Machine learning model · student project",
            "title": "Know your grade in advance",
            "lead": "Answer simple questions about yourself, your family and your studies — the "
                    "model will show which final grade out of 20 you will most likely get, and "
                    "what affects it most.",
            "start": "Get my grade",
            "how_button": "How it works",
            "checks": ["5 short steps", "About 3 minutes", "Answers are not saved"],
            "example_title": "This is how the result looks",
            "example_tag": "example",
            "example_pass": "You will most likely pass.",
            "example_fail": "You will most likely not pass.",
            "example_reason": "The answer that {direction} most: “{label}: {detail}”.",
            "example_up": "helps",
            "example_down": "hurts",
            "example_button": "Take the quiz",
            "pass_mark_label": "10 — pass mark",
            "how_title": "How it works",
            "how_steps": [
                ("You answer questions",
                 "About yourself, your family, studies and free time. You click options — "
                 "almost no typing."),
                ("The model calculates",
                 "It was trained on the answers and final grades of real students and knows how "
                 "much each answer raises or lowers the grade on average."),
                ("You see your grade and tips",
                 "Your likely grade out of 20, what affects it and what you can change to raise it."),
            ],
            "model_title": "What the model uses",
            "model_cards": [
                ("About you", "Gender, age, town or village, time to get to school."),
                ("Family", "Family size, whether parents live together, their education, "
                           "relations at home."),
                ("Studies", "How much you study, past failures, absences, university plans."),
                ("Free time", "Rest, going out with friends, clubs, health, internet at home."),
            ],
            "footer": "Student project for the Introduction to Machine Learning course, team 3D. "
                      "Data: UCI Student Performance.",
        },
        "disclaimer_home": "This is an <b>estimate</b>, not a verdict and not a guarantee. The "
                           "model was trained on data from other students and is wrong by {mae} "
                           "points on average. Your real grade depends on you.",
        "quiz": {
            "steps": {
                "about": ("About you", "Tell us a little about yourself",
                          "Let's start with something simple."),
                "family": ("Family", "A bit about your family",
                           "The model looks at the setting you study in."),
                "study": ("Studies", "How are your studies going?",
                          "This affects the forecast the most."),
                "free": ("Free time", "How do you spend your free time?", "Rest, friends, health."),
                "grades": ("Grades", "Your grades this year",
                           "If you know your grades for periods 1 and 2, the forecast will be "
                           "much more accurate. If not, just press “Skip”."),
            },
            "step_of": "Step {n} of {total}",
            "back": "Back",
            "next": "Next",
            "skip": "Skip",
            "finish": "Get my grade",
            "required": "Please answer this question",
            "missing_step": "Answer the marked questions to continue.",
            "both_grades": "Enter both grades or press “Skip”.",
            "honest_title": "Answer honestly",
            "honest_text": "There are no right answers here. The more accurate your answers, the "
                           "more accurate the forecast.",
            "why_title": "Why these questions?",
            "why_text": "The model learned from the answers of real students and knows how each "
                        "answer is linked to the final grade.",
            "privacy": "Answers are not saved anywhere and are used only for the forecast.",
        },
        "result": {
            "title": "Your estimated final grade",
            "of_20": "of 20",
            "range": "Most likely from {low} to {high}",
            "range_help": "On students it did not see during training, the model is wrong by "
                          "{mae} points on average. That is why we show a range.",
            "bands": {
                "fail": "You will most likely not pass",
                "satisfactory": "You will most likely pass — “satisfactory”",
                "good": "You will most likely pass — “good”",
                "excellent": "You will most likely pass — “excellent”",
            },
            "zones": ["0–9 fail", "10–11", "12–13", "14–15", "16–20 excellent"],
            "pass_fail": "The pass mark is 10 points. Your forecast is below it. Look at what "
                         "pulls the grade down: some of it can be changed.",
            "pass_close": "The pass mark is 10 points. Your forecast is above it, but the margin "
                          "is small: the lower end of the range is below the pass mark.",
            "pass_safe": "The pass mark is 10 points. Your forecast is above it with a good margin.",
            "model_with": "The forecast uses your grades for periods 1 and 2.",
            "model_without": "This forecast is without period grades, so it is less accurate. To "
                             "improve it, add your grades in the “Grades” step.",
            "effects_title": "What affects your grade most",
            "effects_note": "in points, compared with an average student",
            "whatif_title": "What if?",
            "whatif_lead": "Change an answer and see how the forecast changes.",
            "whatif_study": "Study hours per week",
            "whatif_goout": "How often you go out with friends (1–5)",
            "whatif_new": "New forecast",
            "whatif_same": "same as now",
            "whatif_delta": "{value} points",
            "warn_title": "This is a forecast, not a verdict",
            "warn_text": "The model finds patterns in data from other students and does not know "
                         "you personally. It can be wrong, and the effect of a factor is a link, "
                         "not necessarily a cause. Your final grade depends on you.",
            "edit": "Edit answers",
            "home": "Home",
            "expert_title": "For specialists",
            "expert_caption": "Model, data, quality metrics",
            "expert_used": "Model used: **{name}**.",
            "expert_data": "Data: UCI Student Performance (Cortez & Silva, 2008), Portuguese "
                           "language course, {n} students after cleaning (15 students with a "
                           "missing final grade were removed).",
            "expert_split": "Training and test: {n_train} and {n_test} students (80/20, "
                            "random_state=42). The metrics below are on the test set, which the "
                            "model did not see.",
            "expert_model": "Model: StandardScaler + LinearRegression (scikit-learn {version}). "
                            "Without grades: {k1} features, with grades: {k2}.",
            "expert_contrib": "Feature contribution = coefficient × (value − training mean) / "
                              "standard deviation. For a linear model this equals the SHAP values.",
            "expert_cols": ["Model", "MAE", "RMSE", "R²", "CV R² (5 folds)"],
            "expert_rows": {"no_grades": "Without G1/G2 grades", "with_grades": "With G1/G2 grades"},
        },
    },
}


def t(key, lang=DEFAULT_LANG):
    """Return a text by a dotted key, for example t("questions.sex.label", "en")."""
    value = TEXTS[lang]
    for part in key.split("."):
        value = value[part]
    return value
