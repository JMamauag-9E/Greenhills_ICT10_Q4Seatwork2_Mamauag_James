from pyscript import document, display

# Displaying the list of all classmates
class Classmate:
    def __init__(self, name, section, fav_sub):
        self.name = name
        self.section = section
        self.fav_sub = fav_sub

    def introduce(self):
        return f"Hi! I am {self.name} from {self.section}. My favorite subject is {self.fav_sub}."


# Lists of classmates from Emerald
mate1 = Classmate("Annika", "Emerald", "English")
mate2 = Classmate("Kyla", "Emerald", "English")
mate3 = Classmate("Caitlyn", "Emerald", "Music and Arts")
mate4 = Classmate("Joseph", "Emerald", "Values Education")
mate5 = Classmate("Aurelia", "Emerald", "English")

# Stores all classmates in one container
classmates = [mate1, mate2, mate3, mate4, mate5]

# Displays a new student and the lists of classmates
def displaying_output(e):
    document.getElementById("output").innerHTML = ""

    name = document.getElementById("input1").value
    section = document.getElementById("input2").value
    subject = document.getElementById("input3").value

    if name and section and subject:
        new_student = Classmate(name, section, subject)
        classmates.append(new_student)
        display(f"{name} was added to the class.", target="output")

    display("Classmate List:", target="output")

    for person in classmates:
        display(person.introduce(), target="output")

# Codes from w3schools.com