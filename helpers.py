# -------------------------------- youtube_id() -----------------------------------
def youtube_id(url):
    url = url.strip()
    for marker in ["watch?v=", "youtu.be/", "/shorts/"]:
        if marker in url:
            video_id = url.split(marker)[1][:11]
            return video_id if len(video_id) == 11 else None
    return None

# -------------------------------- validate_quiz() -----------------------------------
def validate_quiz(questions):
    good_questions = []
    problems = []

    for i in questions:
        l = len(i["options"])
        if l != 4:
            problems.append(f"Q{i + 1}: has {l} options (expected 4)")
            continue
        elif i["correct_index"] not in range(0, 4):
            problems.append(f"Q{i + 1}: correct_index {i["correct_index"]} is out of range")
            continue
        else:
            uniq_op = set()
            for j in i["options"]:
                uniq_op.add(j.lower().strip())
            if l != len(uniq_op):
                problems.append(f"Q{i + 1}: duplicate options")
            else:
                good_questions.append(i)

    return (good_questions, problems)

# -------------------------------- grade_quiz() -----------------------------------
def grade_quiz(questions, answers):
    score = 0
    results = []

    for question, answer in zip(questions, answers):
        correct_answer = question["options"][question["correct_index"]]
        if correct_answer == answer:
            score += 1
            results.append(
                {
                    "chosen":answer,
                    "correct": correct_answer,
                    "is_correct": True
                }
            )
        else:
            results.append(
                {
                    "chosen":answer,
                    "correct": correct_answer,
                    "is_correct": False
                }
            )
        return (score, results)
