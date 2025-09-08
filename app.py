from flask import Flask, render_template, request, redirect, url_for
import assignment_tracker.services as services

app = Flask(__name__)
services.init_app()

@app.route("/", methods=["GET"])
def index():
    search = request.args.get("search", "")
    sort = request.args.get("sort", "asc")
    filter_status = request.args.get("status", "all")

    assignments = services.get_all_assignments()

    if search:
        assignments = services.search_assignments(search)
    if filter_status in ["Pending", "Completed"]:
        assignments = [a for a in assignments if a[4] == filter_status]
    if sort == "asc":
        assignments = services.sort_assignments()
    elif sort == "desc":
        assignments = list(reversed(services.sort_assignments()))

    # Dashboard summary
    total = len(assignments)
    pending = len([a for a in assignments if a[4]=="Pending"])
    completed = len([a for a in assignments if a[4]=="Completed"])

    return render_template("index.html", assignments=assignments, search=search,
                           sort=sort, filter_status=filter_status,
                           total=total, pending=pending, completed=completed)

@app.route("/add", methods=["GET", "POST"])
def add_assignment():
    if request.method == "POST":
        title = request.form["title"]
        subject = request.form["subject"]
        due_date = request.form["due_date"]
        services.add_assignment(title, subject, due_date)
        return redirect(url_for("index"))
    return render_template("add_edit.html", action="Add")

@app.route("/edit/<int:assignment_id>", methods=["GET", "POST"])
def edit_assignment(assignment_id):
    assignment = services.get_assignment_by_id(assignment_id)
    if request.method == "POST":
        title = request.form["title"]
        subject = request.form["subject"]
        due_date = request.form["due_date"]
        services.edit_assignment(assignment_id, title, subject, due_date)
        return redirect(url_for("index"))
    return render_template("add_edit.html", action="Edit", assignment=assignment)

@app.route("/delete/<int:assignment_id>")
def delete_assignment(assignment_id):
    services.delete_assignment(assignment_id)
    return redirect(url_for("index"))

@app.route("/complete/<int:assignment_id>")
def complete_assignment(assignment_id):
    services.mark_completed(assignment_id)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
