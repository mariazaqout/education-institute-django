def is_student(user):
    return hasattr(user, "student")


def is_teacher(user):
    return hasattr(user, "teacher")
