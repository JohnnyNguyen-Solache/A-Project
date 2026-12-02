class city():
    def __init__(self, name, latitude, longitude, state):
        self.name = name
        self.latitude = latitude
        self.longitude = longitude
        self.state = state
class road():
    def __init__(self, name, length, city1, city2, speed_limit):
        self.name = name
        self.length = length
        self.city1 = city1
        self.city2 = city2
        self.speed_limit = speed_limit
