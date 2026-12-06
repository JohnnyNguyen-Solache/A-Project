import tkinter
from tkinter import ttk
import Class


class app():
    def __init__(self, window):
        self.g = Class.graph()
        self.g.load_cities('cities.txt')
        self.g.load_roads('roads.txt')
        self.city_names = {}
        labels = []
        for c in self.g.cities:
            label = f"{c.name}, {c.state}"
            self.city_names[label] = c.name
            labels.append(label)
        labels.sort()

        window.title("A* Route Finder")

        tkinter.Label(window, text="Start city").grid(row=0, column=0, padx=10, pady=5)
        self.start_box = ttk.Combobox(window, values=labels, state='readonly')
        self.start_box.grid(row=0, column=1, padx=10, pady=5)
        tkinter.Label(window, text="Goal city").grid(row=1, column=0, padx=10, pady=5)
        self.goal_box = ttk.Combobox(window, values=labels, state='readonly')
        self.goal_box.grid(row=1, column=1, padx=10, pady=5)

        self.mode = tkinter.StringVar(value='distance')
        tkinter.Radiobutton(window, text="Shortest distance", variable=self.mode, value='distance').grid(row=2, column=0)
        tkinter.Radiobutton(window, text="Lowest time", variable=self.mode, value='time').grid(row=2, column=1)

        tkinter.Button(window, text="Find path", command=self.find_path).grid(row=3, column=0, columnspan=2, pady=10)

        self.output = tkinter.Text(window, height=16, width=70, state='disabled')
        self.output.grid(row=4, column=0, columnspan=2, padx=10, pady=10)

    def find_path(self):
        start_label = self.start_box.get()
        goal_label = self.goal_box.get()
        mode = self.mode.get()
        if start_label == '' or goal_label == '':
            self.show("Pick a start city and a goal city.")
            return
        start = self.city_names[start_label]
        goal = self.city_names[goal_label]
        if start == goal:
            self.show("The start and goal are the same city.")
            return

        result = self.g.a_star(start, goal, mode)
        if result is None:
            self.show("No path found.")
            return

        cities_path = result[0]
        roads_path = result[1]
        miles = 0
        hours = 0
        lines = []
        if mode == 'time':
            lines.append("Best path by lowest time")
        else:
            lines.append("Best path by shortest distance")
        lines.append("")
        for i in range(len(roads_path)):
            lines.append(f"Takes {roads_path[i].name} from {cities_path[i].name} to {cities_path[i + 1].name} ({roads_path[i].length} miles)")
            miles += roads_path[i].length
            hours += roads_path[i].travel_time()
        lines.append("")
        lines.append(f"Total distance: {miles} miles")
        lines.append(f"Total time: {hours:.2f} hours")
        self.show("\n".join(lines))

    def show(self, text):
        self.output.config(state='normal')
        self.output.delete('1.0', tkinter.END)
        self.output.insert(tkinter.END, text)
        self.output.config(state='disabled')


def main():
    window = tkinter.Tk()
    app(window)
    window.mainloop()


if __name__ == '__main__':
    main()
