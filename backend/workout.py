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
    
    def __str__(self):
        return f"Session ID: {self.id},\n Name: {self.name},\n Duration: {self.duration},\n Date: {self.date},\n Exercises: {[exercise.name for exercise in self.exercises]}"    
    
    def add_exercise(self, exercise):
        self.exercises.append(exercise)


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
        
    def __str__(self):
        return f"Exercise ID: {self.id},\n Name: {self.name},\n Body Part: {self.bodyPart},\n Target: {self.target},\n Sets: {[f'Set Type: {set.set_type}, Reps: {set.reps}, Weight: {set.weight}' for set in self.sets]}"
        
    def add_set(self, set):
        self.sets.append(set)
        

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
        

## Example usage of the classes defined above
session1 = Session(id="01", name="Chest Day", exercises=[], duration=60, date="2023-10-01")
exercise1 = Exercise(id="01qpYSe", name="Push-Up", bodyPart="Chest", target="Pectorals", sets=[])
set1 = Set(set_type="Working", reps=12, weight=135)
set2 = Set(set_type="Working", reps=10, weight=155)

exercise1.add_set(set1)
exercise1.add_set(set2)
session1.add_exercise(exercise1)

print (session1)
print (exercise1)
        
# ! Alert: this deletes the whole table          → red
# ? Query: should this be async?                 → blue
# TODO: add input validation                     → orange
# * Highlight: important note about this function → green
# // old_value = compute_legacy()                → grey, struck through
# Regular comment                                → normal colour