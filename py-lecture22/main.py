print("singe representative \n#####################################################################################################################################################")
# solid programming არის კონცეფცია, რომ ჩვენი კოდი იყოს სტრუქტურულად დაცული, რათა კოდის თითოეულმა ნაწილმა იმუშაოს ეფექტურად
# ამისათვის გვაქვს 5 პრინციპი S-O-L-I-D (SOLID)
# S- single responsibility principe
    # კლასი უნდა იყოს ორიენტირებული ერთი სახეობის საქმის შესრულებაზე მაგ:
    # მონაცემთა ჩაწერიაზე / წამოღებაზე / გაგზავნაზე და ა შ
# example1

# class Report:
#     def __init__(self, data):
#         self.data = data
#
#     def generate_report(self):
#         return f"Report for {self.data}"
#
#
#     def write_report(self, filename):
#         with open(filename, "w") as f:
#             f.write(self.generate_report())
# r = Report("Test")
# r.write_report("report.txt")
# print(r.generate_report())

# ეს კოდი იმუშავებს, მაგრამ ეწინააღმდეგება SOILD-ის პირველ - single responsibility პრინციპს
# შექმნილი კლასი ასრულებს როგორ რეპორტის ჩაწერას ასევე დაგენერირებას და ა შ.
# საქმის უკეთ შესასრულებლად კი უმჯობესია ჩასაწერად ცალკე კლასი შევქმნათ, ხოლო დასაგენერირებლად კი სხვა კლასი შევქმნათ

# Single Representative example2:
# მსგავსად უმჯობესია რომ დასაგენერირებლად შევქმნათ ცალკე კლასი ხოლო ჩასაწერად კი ცალკე კლასი
class Report:
    def __init__(self, data):
        self.data = data

    def generate_report(self):
        return f"Report for {self.data}"

r = Report("Test")
r1 = Report("Parking fine")


class ReportWriter:
    @staticmethod
    # მსგავსი სინტაქსით ვეუბნებით რომ ფუნქციაში გადაცემული ატრიბუტი აუცილებლად უნდა იყოს Report კლასის ინსტასი
    def write_to_file(report:Report, filename):
        # report:Report - გულისხმობს რომ report ატრიბუტი აუცილებლად უნდა იყოს მაღლა შექმნილი Report კლასის ინსტასი
        with open(filename, "w+") as f:
            f.write(report.generate_report())
            # report ატრიბუტს არ გააჩნის generate.report() მეთოდი რადგანაც report ატრიბუტი არის write_to_fileის ატრიბუტი
            # იმისათვის რომ ამ სიტნაქსმა იმუშაოს report ატრიბუტს უნდა მივანიჭოთ Report კლასის ინსტასი წინააღმდეგ შემთხვევაში ატრიბუტს არ ექნება generate_report მეთოდი
            # რადგანაც report მეთოდს ვანიჭნებთ Report კლასის ინსტასს, ამ ინსტასს აქვს ექნება generate_report()
# ამ სინტასით კი როდესაც ფაილს ვქმნით w რეჟიმით, f ცვლადში ვწერთ generate_report მეთოდს
rw = ReportWriter()
rw.write_to_file(r1, "report.txt")
print(r1.generate_report())

print("\nOpen / Close principe\n#########################################################################################################################################")

# O - open/close principe
    # უნდა იყოს ღია გაფართოებისათვის / დახურული უნდა იყოს მოდიფიკაციისათვის
    # როდესაც გვჭირდება ახალი კლასის დამატება უნდა შეგვეძლოს კლასის სტრუქტურის შეცვლის გარეშე
# exapmle1:

# class Discoint:
#     def __init__(self, price):
#         self.price = price
#
#     def discount(self, discount):
#         if discount == "VIP":
#             return self.price * 0.75
#         if discount == "VIP+":
#            return self.price + 0.6
#         else:
#             return self.price
#
# dis = Discoint(100)
# print(dis.discount("VIP"))
# მსგავსად მეთოდი იმუშავებს მაგრამ პრობლემა ისაა რომ კლასის გასაფართოებლად, ახალი მეთოდების დასამატებლად და მოდიფიკაციისათვის არაა შესაფერისი
# მაგ: თუკი გვინდოდა ახალი discount-ის დამატება Loyal ის მაშინ უნდა შეგვეცვალა მთელი მეთოდი, დაგვემატა ახალი if
# ხოლო Open/Close პრინციპი გულისხმობს რომ ძირეულ კლასს არ ვეხებით, არ უნდა შევცვალოთ

# Open/Close example2:
# ამ შემთხვევაში კი ნაცვლად იმისა რომ კლასი შევცვალოთ და
from abc import ABC, abstractmethod
class Discount(ABC):
    def __init__(self, price):
        self.price = price

    @abstractmethod
    def get_discount(self):
        pass

class VIP_Discount(Discount):
    def get_discount(self):
        return self.price * 0.75

class VIP_Plus_Discount(Discount):
    def get_discount(self):
        return self.price * 0.6

VIP = VIP_Discount(200)
VIP_Plus = VIP_Plus_Discount(200)

print(VIP.get_discount())
print(VIP_Plus.get_discount())


print("\nLiskov Substitution principe\n#########################################################################################################################################")

# L - liskov substitution principe
    # შვილობილმა კლასმა არ უნდა დააქვეითოს მშობელი კლასის შესაძლებლობები
# examlpe 1
# class Bird:
#     def fly(slef):
#         return "I can fly"
#
# class Penguin(Bird):
#     def fly(slef):
#         return "I can't fly"
#
# Fl = Penguin()
# print(Fl.fly())

# Liskov substitution example:
# ნაცვლად ამისა უ,ჯობესია შევქმნათ ზოგადი კლასი რომლსაც შეეძლება ზოგადი ფუქნციების შესრულება, დავხლიჩოთ და კლასები შევქმნათ კონკრეტული ფუნქციების შესასრულებლად
# რომლებიც იქნებიან ზოგადი კლასების შვილები და შეეძლებათ როგორც ზოგადი ფუნქციების შესრულება ასევე, კონკრეტული საქმის გაკეთებაც
class Bird():
    def move(slef):
        return "I can move"

f = Bird()
print(f.move())

class Flyable(Bird):
    @staticmethod
    def fly(self):
        return "I can fly"

class Penguin(Bird):
    @staticmethod
    def swim():
        return "I can swim"

penguin = Penguin()
print(penguin.swim())


print("\nInterface Segregation principe\n#########################################################################################################################################")
# კლასს არ უნდა გააჩნდეს ისეთი მეთოდი რომლსაც არ იყენებს და მეთოდები უნდა დაიხლიჩოს პატარა ინტერფეისებად
# class work():
#     def work(self):
#         pass
#
#     def eat(self):
#         pass
#
# class manager(work):
#     def work(self):
#         return "I can work"
#
#     def eat(self):
#         return "I can eat"
#
# class robot (work):
#     def work(self):
#         return "I can work"
#
#     def eat(self):
#         return "I can't eat"

# Interface Segregation example2:
# უმჯობესია დავყოთ პატარა ინტერფეისებად და იუზერს მივანიჭოთ თავისი შესაძლებლობები და ფუნქციები,
# და არა შევქმნათ იუზერი და ყველას სათითაოდ მივანიჭოთ თავისი შესაძლებლობები
# პატარ-პატარა ინტერფეისები მივანიჭოთ იუზერს, პლიუს ამას შეგვიძლია იუზერს რომელსაც კონკრეტული ინტერფესი არ ესაჭიროება არ მივანიჭოთ რათა Lisokovის პრინციპი არ დავარღვიოთ
class workable(ABC):
    @abstractmethod
    def work(self):
        pass

class eatable(ABC):
    @abstractmethod
    def eat(self):
        pass


class manager(workable, eatable):
    def work(self):
        return "I can work"

    def eat(self):
        return "I can eat"

class robot(workable):
    def work(self):
        return "I can work"

cyborg = robot()
print(cyborg.work())

restaurant_manager = manager()
print(restaurant_manager.eat())
print("\nDependacy Inversion principe\n#########################################################################################################################################")
# არ უნდა იყოს დამოკიდებული სხვა კლასზე, რათა კლასის შევლის შემთხვევაშ ფუნქციონალიც არ შეიცვალოს და არ დაირღვეს

class mySQLdatabase:
    @staticmethod
    def connect():
        return "cannected to SQL database"

class app:
    def __init__(self):
        self.bd = mySQLdatabase()

    def run(self):
        return self.bd.connect()

application = app()
print(application.run())
# მსგავსი მიდგომა არასწორია რადგანაც app კლადის დამიკედებული mySQLdatabaseში არსებულ მეთოდზე,

# Dependacy Inversion principe
class Database(ABC):
    @abstractmethod
    def connect(self):
        pass

class MySQLDatabase(Database):
    def connect(self):
        return "connect to MySQL database"

class PostgreSQLDatabase(Database):
    def connect(self):
        return "connect to PostgreSQL database"

class Application:
    def __init__(self, db:Database):
        self.db = db

    def run(self):
        return self.db.connect()


mySQL_app = Application(MySQLDatabase())
postSQL_app  = Application(PostgreSQLDatabase())
print(mySQL_app.run())
print(postSQL_app.run())



