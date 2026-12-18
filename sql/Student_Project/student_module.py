def calculate_average(marks):
    total = sum(marks)
    average = total / len(marks)
    return average


def check_result(average):
    if average >= 40:
        return "Pass"
    else:
        return "Fail"