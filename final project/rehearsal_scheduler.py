import customtkinter as ctk
import json

app = ctk.CTk()

app.title("Musician Rehearsal Scheduler")
app.geometry("900x1000")


#THINGS

musicians = {}
days = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]

#FUNCTIONS

def add_musician (name):
    if name not in musicians:
        musicians[name] = []


def add_unavailable_time (name, day, start, end):
    add_musician (name)
    musicians [name].append ([day, start, end])


def check_conflicts (start, end, unavailable_start, unavailable_end):
    if start < unavailable_end and end > unavailable_start:
        return True
    else:
        return False


def find_conflicts (day, start, end):
    conflicts = []

    for name in musicians:
        for time in musicians [name]:
            if time[0] == day:
                if check_conflicts (start, end, time[1], time[2]):
                    conflicts.append (name)
                    break

    return conflicts

#save musician availability data to a json file.
def save_data():
    file = open("musicians.json", "w")
    json.dump(musicians, file)
    file.close()  


# find and rank all possible rehearsal time slots
# rehearsal time range is 9 - 22
def find_best_time (duration):
    results = []
    for day in days:
        for start in range (9, 22 - duration + 1):
            end = start + duration
            conflicts = find_conflicts (day, start, end)
            results.append ([day, start, end, len (conflicts), conflicts])
    results.sort(key=get_conflict_count)
    return results



#extract the conflict count from each result
def get_conflict_count(result):
    return result[3]

#load musician data
def load_data ():
    file = open ("musicians.json", "r")
    data = json.load (file)
    file.close()
    return data


def add_time_from_gui():
    name = name_entry.get()
    day = day_menu.get()
    start = int(start_menu.get())
    end = int(end_menu.get())
    add_unavailable_time(name, day, start, end)
    save_data()
    print(musicians)

#search best rehearsal time
def search_rehearsal():
    duration = int(duration_menu.get())
    results = find_best_time(duration)

    for result in results:
        day = result[0]
        start = str(result[1])
        end = str(result[2])
        count = str(result[3])
        if len(result[4]) == 0:
            conflicts = "None"
        else:
            conflicts = ", ".join(result[4])
        result_textbox.insert("end", day + " " + start + ":00 - " + end + ":00\n")
        result_textbox.insert("end", "Conflicts: " + count + "\n")
        result_textbox.insert("end", "Unavailable: " + conflicts + "\n\n")





#GUI


musicians = load_data()

name_label = ctk.CTkLabel(app, text="Musician Name")
name_label.pack()
name_entry = ctk.CTkEntry(app, width=200)
name_entry.pack()

day_label = ctk.CTkLabel(app, text="Day (Mon - Sun)")
day_label.pack()
day_menu = ctk.CTkComboBox(app, values=days)
day_menu.pack()

hours = []
for hour in range(24):
    hours.append(str(hour))

start_label = ctk.CTkLabel(app, text="Start Time")
start_label.pack()
start_menu = ctk.CTkComboBox(app, values=hours)
start_menu.pack()

end_label = ctk.CTkLabel(app, text="End Time")
end_label.pack()
end_menu = ctk.CTkComboBox(app, values=hours)
end_menu.pack()


time_button = ctk.CTkButton(
    app,
    text="Submit",
    command=add_time_from_gui
)
time_button.pack()


musician_textbox = ctk.CTkTextbox(app, width=500, height=200)
musician_textbox.pack()

for name in musicians:
    musician_textbox.insert("end", name + "\n")

    for time in musicians[name]:
        day = time[0]
        start = str(time[1])
        end = str(time[2])

        musician_textbox.insert("end", day + " " + start + ":00 - " + end + ":00\n")

    musician_textbox.insert("end", "\n")


#rehearsal duration menu
duration_label = ctk.CTkLabel(app, text="Rehearsal Duration (Hours)")
duration_label.pack()
duration_menu = ctk.CTkComboBox(app, values=["1", "2", "3", "4"])
duration_menu.pack()


search_button = ctk.CTkButton(
    app,
    text="Find Best Rehearsal Times",
    command=search_rehearsal
)
search_button.pack()

result_textbox = ctk.CTkTextbox(app, width=500, height=200)
result_textbox.pack()

app.mainloop()