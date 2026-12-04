
class city():
    def __init__(self, name, latitude, longitude, state):
        self.name = name
        self.latitude = latitude
        self.longitude = longitude
        self.state = state

    def cityInfo(self):
        print(f"City Name: {self.name}")
        print(f"Latitude: {self.latitude}")
        print(f"Longitude: {self.longitude}")
        print(f"State: {self.state}")
class road():
    def __init__(self, name, length, city1, city2, speed_limit=0):
        self.name = name
        self.length = length
        self.city1 = city1
        self.city2 = city2
        self.speed_limit = speed_limit
    def travel_time(self):
        return self.length / self.speed_limit

class graph():
    def __init__(self):
        self.cities = []
        self.roads = []

    def load_cities(self, filename):
        with open(filename, 'r') as file:
            for line in file:
                name, latitude, longitude, state = line.strip().split(',')
                city_obj = city(name, float(latitude), float(longitude), state)
                self.add_city(city_obj)
    def load_roads(self, filename):
        with open(filename, 'r') as file:
            for line in file:
                name, length, city1_name, city2_name, speed_limit = line.strip().split(',')
                city1 = next((c for c in self.cities if c.name == city1_name), None)
                city2 = next((c for c in self.cities if c.name == city2_name), None)
                if city1 and city2:
                    road_obj = road(name, float(length), city1, city2, float(speed_limit))
                    self.add_road(road_obj)

    def add_city(self, city):
        self.cities.append(city)

    def add_road(self, road):
        self.roads.append(road)
    
def main():
    g = graph()
    g.load_cities('cities.txt')
    g.load_roads('roads.txt')

    for city in g.cities:
        city.cityInfo()
        print()

    for road in g.roads:
        print(f"Road Name: {road.name}")
        print(f"Length: {road.length} miles")
        print(f"Connects: {road.city1.name} and {road.city2.name}")
        print(f"Speed Limit: {road.speed_limit} mph")
        print(f"Estimated Travel Time: {road.travel_time()} hours")
        print()