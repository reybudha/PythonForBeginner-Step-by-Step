# Match_case statement (switch): An alternative to using many 'elif' statements 
#                                Execute some code if a variable matches a 'case'
#                                Benefits: cleaner and syntax is more readable

def day_of_week(day):
    match day:
        case 1:
            return "It is Sunday"
        case 2:
            return "It is Monday"
        case 3:
            return "It is Tuesday"
        case 4:
            return "It is Wednesday"
        case 5:
            return "It is Thursday"
        case 6:
            return "It is Friday"
        case 7:
            return "It is Saturday"
        case _:
            return "Not a valid day"


print(day_of_week(1))

# Another Weekend

def is_weekend(day):
    match day:
        case "sunday":
            return True
        case "monday":
            return False
        case "tuesday":
            return False
        case "wednesday":
            return False
        case "thursday":
            return False
        case "friday":
            return False
        case "saturday":
            return True
        case _:
            return "Not a valid day"

print(is_weekend("sunday"))

#Short Form

def is_weekend(day):
    match day:
        case "saturday" | "sunday":
            return True
        case "monday" | "tuesday" | "wednesday" | "thursday" | "friday":
            return False
        case _:
            return False

print(is_weekend("sunday"))