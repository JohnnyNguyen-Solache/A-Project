import math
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
                print("Reading:", repr(line))
                print("Split:", line.strip().split(','))
                if line.strip() == "":
                    continue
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
        
    def get_city(self, name):
        # Finds a city by its name, or returns None.
        for c in self.cities:
            if c.name == name:
                return c
        return None

    def haversine(self, city1, city2):
        # Returns the straight line distance in miles between two cities.
        lat1 = math.radians(city1.latitude)
        lat2 = math.radians(city2.latitude)
        lon_diff = math.radians(city2.longitude - city1.longitude)
        a = math.sin((lat2 - lat1) / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(lon_diff / 2) ** 2
        return 3958.8 * 2 * math.asin(math.sqrt(a))

    def a_star(self, start_name, goal_name, mode='distance'):
        # Finds the best path with A* by 'distance' (miles) or 'time' (hours).
        # Returns (cities, roads, total cost), or None if there is no path.
        start = self.get_city(start_name)
        goal = self.get_city(goal_name)
        if start is None or goal is None:
            raise ValueError(f"Unknown city: {start_name} or {goal_name}")
        if mode != 'distance' and mode != 'time':
            raise ValueError(f"Mode must be 'distance' or 'time', not {mode}")

        # For time, the guess is miles divided by the fastest speed
        divisor = 1
        if mode == 'time':
            for r in self.roads:
                if r.speed_limit > divisor:
                    divisor = r.speed_limit

        # g = cost from the start, f = g + guess to the goal
        g = {}
        f = {}
        parent = {}
        for c in self.cities:
            g[c.name] = float('inf')
        g[start.name] = 0
        f[start.name] = self.haversine(start, goal) / divisor
        open_list = [start]

        while len(open_list) > 0:
            # Take the city with the lowest f
            current = open_list[0]
            for c in open_list:
                if f[c.name] < f[current.name]:
                    current = c
            open_list.remove(current)

            # Stop when the goal comes off the list
            if current == goal:
                break

            # Check each road leaving this city
            for r in self.roads:
                if r.city1 == current:
                    neighbor = r.city2
                elif r.city2 == current:
                    neighbor = r.city1
                else:
                    continue
                # Cost of this road in miles or hours
                if mode == 'time':
                    cost = r.travel_time()
                else:
                    cost = r.length
                # Keep this way only if it is cheaper
                if g[current.name] + cost < g[neighbor.name]:
                    g[neighbor.name] = g[current.name] + cost
                    f[neighbor.name] = g[neighbor.name] + self.haversine(neighbor, goal) / divisor
                    parent[neighbor.name] = (current, r)
                    if neighbor not in open_list:
                        open_list.append(neighbor)

        if g[goal.name] == float('inf'):
            return None

        # Walk back from the goal to the start
        cities_path = [goal]
        roads_path = []
        while cities_path[0] != start:
            previous, r = parent[cities_path[0].name]
            cities_path.insert(0, previous)
            roads_path.insert(0, r)
        return cities_path, roads_path, g[goal.name]

    def print_path(self, result):
        # Prints each road taken, then the total distance and time.
        if result is None:
            print("No path found")
            return
        cities_path = result[0]
        roads_path = result[1]
        miles = 0
        hours = 0
        for i in range(len(roads_path)):
            print(f"Takes {roads_path[i].name} from {cities_path[i].name} to {cities_path[i + 1].name}")
            miles += roads_path[i].length
            hours += roads_path[i].travel_time()
        print(f"Total distance: {miles} miles")
        print(f"Total time: {hours:.2f} hours")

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

    # Examples for running in the Class.py
    #g.print_path(g.a_star('Clovis', 'Gilbert', 'distance'))
    #g.print_path(g.a_star('Clovis', 'Gilbert', 'time'))
