import assignment_tracker.db as db
import assignment_tracker.dsa_utils as dsa

def init_app():
    db.create_table()

def add_assignment(title, subject, due_date):
    db.insert_assignment(title, subject, due_date)

def get_all_assignments():
    return db.fetch_all_assignments()

def get_assignment_by_id(assignment_id):
    return db.fetch_assignment_by_id(assignment_id)

def edit_assignment(assignment_id, title, subject, due_date):
    db.update_assignment(assignment_id, title, subject, due_date)

def mark_completed(assignment_id):
    db.update_status(assignment_id, "Completed")

def delete_assignment(assignment_id):
    db.delete_assignment(assignment_id)

def sort_assignments():
    rows = db.fetch_all_assignments()
    return dsa.sort_by_due_date(rows)

def search_assignments(keyword):
    rows = db.fetch_all_assignments()
    return dsa.search_by_title(rows, keyword)
