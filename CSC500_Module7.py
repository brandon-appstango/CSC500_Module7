# Module 7 Critical Thinking Assignment

def get_course_info(course, rooms, instructors, times):
    course = course.upper()

    if course in rooms and course in instructors and course in times:
        return rooms[course], instructors[course], times[course]
    else:
        return None


def main():
    room_numbers = {
        "CSC101": "3004",
        "CSC102": "4501",
        "CSC103": "6755",
        "NET110": "1244",
        "COM241": "1411"
    }

    instructors = {
        "CSC101": "Haynes",
        "CSC102": "Alvarado",
        "CSC103": "Rich",
        "NET110": "Burke",
        "COM241": "Lee"
    }

    meeting_times = {
        "CSC101": "8:00 a.m.",
        "CSC102": "9:00 a.m.",
        "CSC103": "10:00 a.m.",
        "NET110": "11:00 a.m.",
        "COM241": "1:00 p.m."
    }

    try:
        course_input = input("Enter a course number: ")
        result = get_course_info(course_input, room_numbers, instructors, meeting_times)

        if result is None:
            print("Course not found.")
        else:
            room, instructor, time = result
            print("Room Number:", room)
            print("Instructor:", instructor)
            print("Meeting Time:", time)

    except:
        print("Invalid input.")


main()
