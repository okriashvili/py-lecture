import csv
import json
import pickle
from traceback import print_tb

print("SERIALIZATION / DESERIALIZATION")
# სერიალიზაცია გამოიყენება ბექენდიდან ფრონთში მონაცემთა მიმოცვლისათვის - ბექიდან მომნაცემი გააგზავნოს ფრონტში
# ამისათვის იყენებს JSON ფორმატს და pickle ბიბლიოთეკას
# piclke ახდენს პითონის ობიექტების ორობით(binary) ფორმატში გადაყავს და ისე აგზავნის ინფორმაციას



# მონაცემების სერიალიზაცია და დესერიალიზაცია, ჩვენით დავწეროთ კოდი:
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# nums ლისტში არსებული ციფრები უნდა ჩავწეროთ ფაილში, ამიტომ ჯერ საჭიროა რო ისინი გადავაქციოთ ტექსტურ სტრინგ ტიპად
serialized_nums = ",".join([str(nums) for nums in nums])

with open("nums.txt", "w+") as f:
    f.write(serialized_nums)
# ამ მეთოდით მოვახდინეთ მონაცემის nums ლისტში არსებული მონაცემის სერიალიზაცია, გადავეცით ფაილს და იქ შევინახეთ იგი
with open("nums.txt", "r+") as f:
    data = f.read()
    print(data)
# r მეთოდით კი წავიკითხეთ ეს ფაილი და დავპრინტეთ


# მაგრამ იმისათვის რომ მოვახდინოთ ამ მონაცემების დესერიალიზაცია ამისათვის ისევ უნდა გადმოვაქციოთ მონაცემები იმ ტიპად რომელიც იყო სერიალიზაციამდე
# ამისათვის ისევ უნდა გადავიაროთ სერიალიზებულ ნუმ-ზე
deserialized_nums = [int(num)for num in serialized_nums.split(",")]
# serialized_nums -  მძიმით დავხლიჩეთ შიგნით არსებული ელემენტები / შემდეგ გადავიარეთ for ციკლით მასზე,
# ბოლოს კი ელემენტები გადავაქციეთ int ტიპის მონაცემად და მოვახდინეთ დესერიალიზაცია



print("class serialization and deserialization # ##############################################################################################")
# კლასის დესერიალიზაცია
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __repr__(self):
        return f'Person({self.name}, {self.age})'
person1 = Person("John", 23)
person2 = Person("Bob", 18)

# სერიალიზაციიასთვის person-ობიექტი გადავიყვანეთ დიქტში
def serialize_data(person):
    return {"name": person.name, "age": person.age}

# სერიალიზაციისათვის, serialize_data მეთოდს გადავეცით person ის ობიექტები
serialized_person1 = serialize_data(person1)
serialized_person2 = serialize_data(person2)
print(f"serialized person {serialized_person1}")
print(f"serialized person {serialized_person2}")

# სერიალიზაციის შემდგომ, დესერიალიზაციისათვის ისევ ლისტში დავაბრუნეთ serialized_data
def deserialize_data(person):
    return Person(person["name"], person["age"])

# ცვლადში შევინახეთ შედეგი, deserialize_data-ს დესერიალიზაციისათვის გადავეცით სერიალიზებული ლისტი და არა საწყილი სილტი
deserialized_person1 = deserialize_data(serialized_person1)
deserialized_person2 = deserialize_data(serialized_person2)
print(f"deserialized person {deserialized_person1}")
print(f"deserialized person {deserialized_person2}")


# JSON მეთოდი#########################################################################
print("# JSON მეთოდი#########################################################################")
# პირველრიგში ვაიმპორტებთ json მოდულს
# json მოდულით ხდება მონაცემების სერიალიზაცია და დესერიალიზაცია რომელსაც გააჩნია 4 მეთოდი:
# dump/dums - სერიალიზაციისათვის
# load/loads - დესერიალიზაციისათვის
import json

# შევქმენით ორი studentის ობიექტი
student1 = {
    "name": "John",
    "lastname": "Smith",
    "age": 23,
    "gender": "Male",
    "grades": [10, 6, 8, 7, 9, 10, 10],
    "course" : {
        "name" : "Python",
        "lecturer": "otar"
    },
    "is_active": True,
}

student2 = {
    "name": "Bob",
    "lastname": "Doe",
    "age": 21,
    "gender": "Male",
    "grades": [7, 9, 10, 10],
    "course" : {
        "name" : "Python",
        "lecturer": "otar"
    },
    "is_active": True,
}
student = [student1, student2]
# json ფაილში ჩასაწერად უნდა გავხსნათ ფაილი json ფორმატის სახით .json გაგრძელებით
with (open("student.json", "w") as f):
    # სერიალიზაციისათვის გამოიყენება json.dump
    # ხოლო json.dump მეთოდით ვწერთ მონაცემს იმ სახით რა სახითსაც გვაქვს
    # dump მეთოდის მეშვეობით არაა საჭირო ელემენტების ტექსტურ ტიპად გადაყვანა
    json.dump(student1, f, indent=4)


# json.dump მეთოდი იმ სახით გაატანს მონაცემს რა ტიპისაც გვაქვს
# ჯერ ვწერთ ობიექტის ცვლადს, შემდეგ ფაილის დასახელებას და ბოლოს indent რომელიც აკეთებს ინდენტაციას და სფეისებით დააშორებს გვერდიდან რათა უკეთ წასაკითხი იყოს


# დესერიალიზაციისათვის გამოიყენება json.load მეთოდი
with open("student.json", "r") as f:
    # დესერიალზაციის დროს იგივე მონაცემთა ტიპად აბრუნებს ელემენტებს როგორც თავიდან იყო
    json_data = json.load(f)
    print(f"deserialized data: {json_data}")
    print(type(json_data))


# dumps და dump მეთოდი
# json_dumps_data = json.dumps(json_data, indent=4)
# print(type(json_dumps_data))
# # განსხვავება dump და dumps შორის არის ის რომ dump აბრუნებს იმ მონაცემთა ტიპს რაშიც მონაცემები გვიწერია
# # ხოლო, dumps კი გადაყავს str ტიპად, ბაითებშო აკეთებს კონვერტაციას
#
# # json.loads მეთოდი
# print("##################################################")
# json_loads_data = json.loads(json_dumps_data)
# print(json_loads_data)
# print(type(json_loads_data))
# # json.load მეთოდი დესერიალიზაციისათვის ფაილიდან კითულობს ობიექტს,
# # ხოლო json.loads მეთოდი კი ბაიტებიდან გადაყავს პითონის ობიექტში


student_list = ["malkhaz", "nika", "lasha", "barkala", "toro", "beqa"]
with open("student_list.json", "w+") as file:
    serliazed_student = json.dumps(student_list)

