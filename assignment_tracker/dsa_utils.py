from datetime import datetime

def sort_by_due_date(assignments):
    return sorted(assignments, key=lambda x: datetime.strptime(x[3], "%Y-%m-%d"))

def search_by_title(assignments, keyword):
    keyword = keyword.lower()
    return [a for a in assignments if keyword in a[1].lower() or keyword in a[2].lower()]
