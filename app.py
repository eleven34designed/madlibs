from flask import Flask, render_template, request
from stories import story   # imports the example Story instance from stories.py

app = Flask(__name__)

@app.get("/")
def show_form():
    """Homepage: show a form with inputs for each prompt in the story."""
    return render_template(
        "form.html",
        prompts=story.prompts,   # e.g. ["place","noun","verb","adjective","plural_noun"]
        title="Mad Libs"
    )

@app.get("/story")
def show_story():
    """Generate the story text from submitted answers and show it."""
    # Build a dict like {"place": "...", "noun": "...", ...}
    answers = {p: request.args.get(p, "") for p in story.prompts}
    text = story.generate(answers)
    return render_template("story.html", text=text, title="Your Story")

if __name__ == "__main__":
    app.run(debug=True)
