from exercisedb import api_url, response, id_response, body_part_response

#print(api_url)


'''
    Values:
        id: Unique identifier for the session
        name: Name of the session
        exercises: List of Exercise objects
        duration: Duration of the session
        date: Date of the session
'''
class Session:
    def __init__(self, id, name, exercises, duration, date):
        self.id = id
        self.name = name
        self.exercises = exercises
        self.duration = duration
        self.date = date


'''
    # * This is eventually gonna use the data from the exercise db to create a workout session, but for now it just uses hardcoded data
    Values:
        id: Unique identifier for the exercise
        name: Name of the exercise
        bodyPart: Body part targeted by the exercise
        target: Target muscle group for the exercise
        sets: List of Set objects representing the sets for the exercise
'''
class Exercise:
    def __init__(self, id, name, bodyPart, target, sets):
        self.id = id
        self.name = name
        self.bodyPart = bodyPart
        self.target = target
        self.sets = sets
        

'''
    Values:
        set_type: Type of the set (e.g., warm-up, working, drop set)
        reps: Number of repetitions for the set
        weight: Weight used for the set
'''

class Set:
    def __init__(self, set_type, reps, weight):
        self.set_type = set_type
        self.reps = reps
        self.weight = weight
        
        
        
# ! Alert: this deletes the whole table          → red
# ? Query: should this be async?                 → blue
# TODO: add input validation                     → orange
# * Highlight: important note about this function → green
# // old_value = compute_legacy()                → grey, struck through
# Regular comment                                → normal colour