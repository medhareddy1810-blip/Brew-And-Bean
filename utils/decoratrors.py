
def activity_log(function):

    def wrapper(*args, **kwargs):

        print("\nActivity:", function.__name__)

        result = function(*args, **kwargs)

        return result

    return wrapper
