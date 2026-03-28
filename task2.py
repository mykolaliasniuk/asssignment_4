def get_successful_students(students_list, passing_score=60):

    seccessful = {}
    for students in students_list:
        name = students["name"]
        scores = students["scores"]

        seccessful_students = True
        sum=0
        count=0

        for subject in scores:
            score = scores[subject]
            sum += score
            count += 1
            if score < passing_score:
                seccessful_students = False
                break

        if seccessful_students:
            avg = sum/count
            seccessful[name] = round(avg, 1)
    return seccessful

students_math_results = [
{"name": "Олександр", "scores": {"Calculus": 85,
"Algebra": 90, "Discrete Math": 78}},
{"name": "Марія", "scores": {"Calculus": 65, "Algebra":
55, "Discrete Math": 70}},
{"name": "Іван", "scores": {"Calculus": 92, "Algebra": 88,
"Discrete Math": 95}},
{"name": "Анна", "scores": {"Calculus": 45, "Algebra": 60,
"Discrete Math": 50}}
]

print(get_successful_students(students_math_results))