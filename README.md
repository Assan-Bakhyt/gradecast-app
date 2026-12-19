# GradeCast: final grade forecast

**Team 3D · Project 10**
CSCI3237 Introduction to Machine Learning, KBTU · Instructor: Dr. Khaled Mohamad

| Team member | Role |
|---|---|
| Nurzhanov Amirkhan | EDA Lead |
| Assan Bakhyt | Modelling Lead |
| Abdykhalyk Nazerke | Report and Presentation Lead |

GradeCast is a web app that predicts a student's final grade in the Portuguese
language course on a 0–20 scale. The student answers a short quiz about
themselves, their family and their study habits, and a Linear Regression model
trained on real school data shows the most likely grade and what affects it.

**Live app:** https://gradecast3d.streamlit.app (no login, works on a phone; add `?lang=en`, `?lang=ru` or `?lang=kz` to choose the language)

---

## Contents

1. [How to use the app](#1-how-to-use-the-app)
2. [The model in short](#2-the-model-in-short)
3. [Run it on your computer](#3-run-it-on-your-computer)
4. [How it works inside](#4-how-it-works-inside)
5. [Project files](#5-project-files)
6. [Train the models again](#6-train-the-models-again)
7. [Tests](#7-tests)
8. [Deploy](#8-deploy)
9. [Our decisions](#9-our-decisions)
10. [Limits](#10-limits)

---

## 1. How to use the app

1. Open the app and press **Get my grade**.
2. Answer the quiz. It has 5 short steps and takes about 3 minutes:

   | Step | What we ask |
   |---|---|
   | 1. About you | sex, age, city or village, travel time to school |
   | 2. Family | family size, parents together or apart, parents' education, family relations |
   | 3. Study | study time, past failures, absences, plans for university, paid classes, family help |
   | 4. Free time | free time, going out, health, internet, activities, relationship |
   | 5. Grades | first and second period grades (**optional**, you can skip it) |

3. Press **Get my grade**. The result page shows:
   - the predicted grade and its likely range,
   - a coloured 0–20 scale: fail, satisfactory, good, excellent,
   - the 5 answers that raise or lower the grade the most,
   - a "What if?" block: change study time or going out and see the new grade,
   - the real test metrics of the model.

The app has three languages (English, Russian, Kazakh) and a light and a dark
theme. It works on a computer and on a phone. Answers are not saved anywhere.

## 2. The model in short

- **Data:** UCI Student Performance dataset, Portuguese course, 649 students.
  We removed 15 students with a final grade of 0 but non-zero earlier grades
  (their final grade is most likely missing), so **634 students** are left.
- **Split:** 80% train (507 students), 20% test (127 students), `random_state=42`.
- **Model:** `StandardScaler` + `LinearRegression` from scikit-learn.
  In our project notebook Linear Regression was better than the Decision Tree
  and KNN, so we use it here.
- **Two versions of the model.** Earlier grades say a lot about the final grade,
  so the app has two models:

| Model | Used when | Features | Test MAE | Test RMSE | Test R² | 5-fold CV R² |
|---|---|---|---|---|---|---|
| Without grades | step 5 skipped | 20 | 1.99 | 2.43 | 0.28 | 0.29 ± 0.04 |
| With grades | both G1 and G2 given | 22 | 0.72 | 0.91 | 0.90 | 0.87 ± 0.06 |

MAE 1.99 means that the prediction is wrong by about 2 points on average.
The app shows this as the range: prediction ± MAE.

## 3. Run it on your computer

You need **Python 3.11 or newer** (we use 3.12).

```
git clone https://github.com/Assan-Bakhyt/gradecast-app.git
cd gradecast-app
python -m venv .venv
```

Turn on the virtual environment:

```
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # macOS / Linux
```

Install the libraries and start the app:

```
pip install -r requirements.txt
streamlit run app.py
```

The app opens in the browser at http://localhost:8501.
This is also our backup plan for the live demo.

## 4. How it works inside

```
quiz answers  ->  features  ->  saved model  ->  result page
(session_state)   (core/features.py)  (models/*.joblib)  (ui/result.py)
```

1. The answers are kept in `st.session_state` while the browser tab is open.
2. `core/features.py` turns them into the same columns the model was trained on,
   for example `parent_edu = (Medu + Fedu) / 2` and `absences_log = log(1 + absences)`.
3. `core/model.py` loads the saved `.joblib` model once. **The app never trains
   the model**; training happens only in `train.py`.
4. `core/predict.py` makes the prediction, the range, the grade band and the
   contribution of every answer.

The main function is:

```python
from core.predict import predict
result = predict(answers)
# result = {"prediction", "range", "band", "passed", "model", "contributions"}
```

## 5. Project files

| File or folder | What it does |
|---|---|
| `app.py` | Starts the app and shows one of three screens: home, quiz, result |
| `train.py` | Trains both models and saves them with their test metrics |
| `i18n.py` | All texts of the app in English, Russian and Kazakh |
| `core/questions.py` | The quiz steps and the allowed answers |
| `core/features.py` | Answers -> model features (`train.py` uses the same code) |
| `core/model.py` | Loads the saved models |
| `core/predict.py` | `predict(answers)`: grade, range, band, contributions |
| `ui/` | The three screens and their parts |
| `assets/style.css` | Colours, light and dark theme, layout for phones |
| `assets/theme.js` | The light/dark switch in the browser |
| `models/` | Saved models (`.joblib`) and `metrics.json` with their real test scores |
| `tests/` | Automatic tests (pytest) |
| `requirements.txt` | Library versions for running the app |

## 6. Train the models again

The trained models are already in `models/`, so you do not need this to run the app.

1. Download `student-por.csv` from the
   [UCI Student Performance dataset](https://archive.ics.uci.edu/dataset/320/student+performance).
2. Run:

```
python train.py --data path/to/student-por.csv
```

This writes `models/model_no_grades.joblib`, `models/model_with_grades.joblib`
and `models/metrics.json`.

## 7. Tests

```
pip install -r requirements-dev.txt
pytest
```

The tests check:
- that every answer turns into the right number for the model,
- that the prediction is always between 0 and 20,
- that the app uses the model without grades when G1 and G2 are missing,
- the grade band borders: 9/10, 13/14 and 15/16,
- that every text exists in all three languages,
- the quiz itself: next and back, required questions, skipping step 5,
  editing answers, changing the language.

One test needs the dataset file and is skipped when it is not there.

## 8. Deploy

The app runs on Streamlit Community Cloud from this public repository.

1. Go to https://share.streamlit.io and sign in with GitHub.
2. Create app -> this repository, branch `main`, main file `app.py`.
3. In **Advanced settings** choose **Python 3.12**.
4. Press **Deploy**.

Keep `scikit-learn==1.10.0` in `requirements.txt`. The models were saved with
this version, and a different version may fail to load them.

## 9. Our decisions

- **Fewer questions than in the notebook.** The notebook model has 37 features.
  Nine dataset columns are not in the quiz: `school`, `Mjob`, `Fjob`, `reason`,
  `guardian`, `schoolsup`, `nursery`, `Dalc`, `Walc`. We trained the app model
  without them instead of filling them with a default value. The quality stayed
  almost the same: test MAE 1.989 vs 1.964 in the notebook, R² 0.279 vs 0.270.
- **Grade bands** use the rounded grade shown on the screen: 0–9 fail,
  10–13 satisfactory, 14–15 good, 16–20 excellent. So 9.5 is shown as 10 and
  counts as a pass.
- **Contributions.** In a linear model the prediction is the average grade plus
  one term for each feature: `coef * (x - mean) / std`. Each term shows how many
  points an answer adds or takes away compared with an average student.
  For a linear model this is the same as SHAP values.
- **Only one grade given.** The model with grades needs both G1 and G2, so the
  app asks for both or for skipping the step.
- **Privacy.** Answers live only in the open browser tab. Nothing is written to
  disk or to logs. The browser remembers only the chosen theme.
- **Language in the link.** `?lang=en`, `?lang=ru` or `?lang=kz` opens the app
  in that language. Answers stay when the language changes.
- **Light motion.** Short one-time animations only, so the app stays fast on phones.
  If "reduce motion" is turned on in the system, animations are off.

## 10. Limits

- The model explains only about 28% of the differences in final grades
  (R² 0.28) without earlier grades. Many things that matter, such as a student's
  real level, are not in the quiz.
- The data comes from two schools in Portugal (2005–2006), so the forecast
  may not fit other schools or countries.
- Predictions are pulled toward the middle of the scale: very weak and very strong
  students get less extreme grades than they really have.
- This is a student project. **The forecast is not a real grade** and should not
  be used for decisions about a student.

---

Data: P. Cortez and A. Silva, "Using Data Mining to Predict Secondary School
Student Performance", 2008. UCI Machine Learning Repository.
