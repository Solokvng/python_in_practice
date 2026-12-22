n = int(input())
grades = {}

for _ in range(n):
    parts = input().split()
    cmd = parts[0]
    if cmd == "put":
        student, course, score = parts[1], parts[2], int(parts[3])
        if student not in grades:
            grades[student] = {}
        grades[student][course] = score

        # TODO: store parts[3] (as an int) for student parts[1], course parts[2]
        
    elif cmd == "get":
        student, course = parts[1], parts[2]
        if student in grades and course in grades[student]:
            print(grades[student][course])
        # TODO: print the score, or n/a
        else: 
            print("n/a")
    elif cmd == "drop":
        student, course = parts[1], parts[2]
        if student in grades and course in grades[student]:
            del grades [student][course]
            if not grades [student]:
                del grades[student]
        # TODO: remove the entry; forget a student with no courses left
        
    elif cmd == "report":
        # TODO: print course=score pairs sorted by course, or no such student
        student = parts[1]
        if student not in grades:
            print("no such student")
        else: 
            items = [f"{c}={grades[student][c]}" for c in sorted(grades[student])]
            print(" ".join(items))
    elif cmd == "best":
        # TODO: print the top student and score for the course, or none
        course = parts[1]
        best_student = None
        best_score = -1
        for student, courses in grades.items():
            if course in courses:
                score = courses[course]
                if score > best_score or (score == best_score and student < best_student):
                    best_student = student
                    best_score = score
        if best_student is None:
            print("none")
        else:
            print(f"{best_student} {best_score}")  