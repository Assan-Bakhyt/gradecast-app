# Grade forecast app (Streamlit)

A web app that predicts a student's final grade `G3` (0–20) from a short quiz.
It uses the Linear Regression model from our project (UCI Student Performance,
Portuguese course). The interface is in Russian, Kazakh and English, with a light
and a dark theme.

## Run

```
pip install -r requirements.txt
streamlit run app.py
```

## Train the models again

The saved models are already in `models/`. To train them again (for example after
a change in `core/features.py`):

```
python train.py                      # uses ../data/student-por.csv
python train.py --data path/to/student-por.csv
```

This writes `models/model_no_grades.joblib`, `models/model_with_grades.joblib` and
`models/metrics.json` (the real test metrics shown in the app).

## Tests

```
pip install -r requirements-dev.txt
pytest
```

## Structure

```
app.py              entry point: home -> quiz -> result through st.session_state
train.py            trains both models, saves them and their test metrics
i18n.py             all interface texts: ru, kz, en (the same keys in every language)
core/questions.py   quiz steps and the allowed value of every answer
core/features.py    answers -> model features (the same code is used in train.py)
core/model.py       loads the saved models once (no retraining in the app)
core/predict.py     predict(answers) -> prediction, range, band, passed, model, contributions
ui/                 screens (home, quiz, result) and shared HTML pieces
assets/style.css    styles, dark theme colours, animations
assets/theme.js     light/dark switch (runs in the browser)
tests/              pytest: mapping, predict, languages, navigation (AppTest)
```

## Decisions and assumptions

- **Features.** The project notebook model uses 37 features. Nine dataset columns
  are not asked in the quiz: `school`, `Mjob`, `Fjob`, `reason`, `guardian`,
  `schoolsup`, `nursery`, `Dalc`, `Walc`. We removed them from the app model
  instead of filling in a default value. The quality stayed the same: test MAE
  1.989 vs 1.964, RMSE 2.431 vs 2.445, R² 0.279 vs 0.270, CV R² 0.287 in both.
- **Preprocessing** is the same as in the notebook: drop the 15 students with
  `G3 = 0` but `G1` or `G2` above 0; `parent_edu = (Medu + Fedu) / 2`;
  `absences_log = log(1 + absences)`; yes/no and other two-value columns -> 0/1 in
  alphabetical order; 80/20 split with `random_state=42`;
  `StandardScaler + LinearRegression`.
- **Two models.** Step 5 (grades) can be skipped. With both `G1` and `G2` the app uses
  the model with grades (test MAE 0.720, R² 0.899), otherwise the model without them
  (test MAE 1.989, R² 0.279). With only one grade the quiz asks for both or "Skip".
- **Range** = prediction ± test MAE of the used model, rounded and clipped to 0–20.
- **Band** is taken from the rounded grade shown on the screen: 0–9 fail, 10–13
  satisfactory, 14–15 good, 16–20 excellent. So 9.5 is shown as 10 and counts as a pass.
- **Contributions.** For a linear model with a scaler the prediction is exactly
  `intercept + sum(coef * (x - mean) / std)`, and the intercept is the average grade
  of the training students. Each term is how many points an answer adds or takes away
  compared with an average student. This is the same as SHAP values for a linear model,
  so the app does not need the `shap` library.
- **Privacy.** Answers are kept only in `st.session_state` of the open browser tab.
  Nothing is written to disk or to logs, and usage statistics are off. The browser
  keeps only the chosen theme (`localStorage`, key `gf-theme`).
- **Languages.** The switch in the header changes `st.session_state.lang` and the
  address (`?lang=en`, `?lang=kz`), so a link opens in the right language. Answers stay
  when the language changes. The Kazakh texts should be checked by a native speaker.
- **Theme.** The theme is the `data-theme` attribute of the page; `style.css` changes
  its colour variables. The switch runs in the browser without a server call. The new
  theme opens as a circle from the theme button (View Transitions API); browsers without
  it change the theme at once.
- **Motion.** Kept small so the app stays fast on phones: short one-time fade-ins
  (opacity and transform only), the grade counts up from 0, the marker moves along
  the scale, bars grow, step changes slide left or right, and the theme switch opens
  as a circle. No endless animations and no blur filters. With "reduce motion" turned
  on in the system all animations are off.
- **Phones.** The header stays one row: below 480 px the app name and the duplicate
  header buttons are hidden (the same buttons are on the page), and the scale shows
  only its end labels.
- **Texts.** Some texts from the design mockups said that the model "looks for similar
  students". That describes KNN, not our model, so we changed them.

## Deploy (Streamlit Community Cloud)

1. Put the content of this folder in the root of a **public** GitHub repository,
   including `models/` and `.streamlit/`.
2. On share.streamlit.io: New app -> the repository -> main file `app.py`.
   In "Advanced settings" choose Python 3.12 (pandas 3 needs Python 3.11 or newer).
3. Keep `scikit-learn==1.10.0` in `requirements.txt`: it is the version the models
   were saved with.
