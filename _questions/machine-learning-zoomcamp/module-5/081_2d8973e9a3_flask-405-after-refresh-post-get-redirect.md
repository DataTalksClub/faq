---
id: 2d8973e9a3
question: Why does my Flask app return “Method Not Allowed” (405) after I submit a
  form and refresh the page?
sort_order: 81
---

Use Post/Redirect/Get when a browser submits a form. Have the POST handler process the form, then return a 303 redirect to a page that accepts GET. Refreshing then repeats the GET and keeps the submission from running again.

```python
from flask import Flask, redirect, url_for

app = Flask(__name__)

@app.post("/predict-form")
def predict_form():
    # Process the submitted form here.
    return redirect(url_for("result"), code=303)

@app.get("/result")
def result():
    return "Result page"
```

If a front end calls a JSON-only POST endpoint, keep that endpoint POST-only and refresh the front-end page instead. See [Flask's routing guide](https://flask.palletsprojects.com/en/stable/quickstart/#http-methods).
