import json
import pickle
book = {
    "title": "diveine comedy",
    "author": "dante alighiare",
    "date": 1354,
    "language": "latin",
    "page": 488
}

book_json = json.loads(json.dumps(book))
print(book_json["title"])


json_string = '{"title": "To Kill a Mockingbird", "author": "Harper Lee", "year": 1960}'
json_obj = json.loads(json_string)
print(json_obj)
print(type(json_obj["year"]))

#
# # with open("book.json", "w") as f:
# #     book_json = json.dumps(book, indent=4)
#
# book_json = json.dumps(book, indent=4)
#
# with open("book.txt", "w") as f:
#     f.write(book_json)
#
# loads_json = json.loads(book_json)
#
# print(f"load json: {loads_json}")
# print(f"loads_json type is: {type(loads_json)}")
#
# print(book_json)
#
# print(type(book_json))
#
# with open('book.json', 'w') as f:
#     f.write(book_json)
#
#
# with open('book.json', 'r') as f:
#     read_json = json.load(f)
#     print(read_json['title'])
#     print(f"load_json type is: {type(read_json)}")

# Task 5: Update JSON Data
# Objective: Write a Python script that updates a value in a JSON object and saves it back to a file.
# Instructions:
# Read a JSON file containing a list of products.
# Update the price of a specific product.
# Write the updated list back to the same file.
store = {
    "farming": {
        "vegitable": ["cucumber", "potato", "eggplant", "zuchinni", "tomato"],
        "price":{
            "cucumber": 1.5,
            "potato": 2.5,
            "eggplant": 3,
            "zuchinni": 3,
            "tomato": 1.3
        }
    }
}

store_json = json.loads(json.dumps(store))
print(type(store_json))

store_json["farming"]["price"]["cucumber"] = 2
print(store_json["farming"]["price"]["cucumber"])
with open("store.json", "w") as file:
    json.dump(store_json, file, indent=4)



import json


file_name = 'products.json'
product = [
    {"name": "Laptop", "price": 999.99},
    {"name": "Smartphone", "price": 499.99},
    {"name": "Tablet", "price": 299.99}
]
with open(file_name, "w") as file:
    json.dump(product, file, indent=4)

with open('products.json', 'r') as f:
    products = json.load(f)  # Load the JSON data into a Python object

# Step 2: Update the price of a specific product
product_name_to_update = "Smartphone"
new_price = 399.99

for product in products:
    if product['name'] == product_name_to_update:
        product['price'] = new_price  # Update the price
        break  # Exit the loop once the product is found

# Step 3: Write the updated list back to the same file
with open(file_name, 'w') as f:
    json.dump(products, f, indent=4)  # Write the updated data to the file

print(f"The price of '{product_name_to_update}' has been updated to {new_price}.")

# Create a JSON file representing a company with employees (each employee having a name and a list of skills).
# Read the JSON file and print each employee's name and their skills.

employees = [
    {
        "name": "bob",
        "skills":"html/css, javascript, php",
    },

    {
        "name": "alice",
        "skills": "python, c#",
    },

    {
        "name": "charles",
        "skills": "SQL, data_base, java",
    },

    {
        "name": "john",
        "skills": "flutter/dart",
    },
    {
        "name": "OP",
        "skills": "Full-stack developer",
    }

]



with open("employees.json", "w") as file:
    json.dump(employees, file, indent=4)
#
#
#
#
with open("employees.json", "r") as file:
     employees = json.load(file)

     employees.remove(employees[1])

     print(employees[1])


employees_json = json.loads(json.dumps(employees))
for i in employees_json:
    print(f"Name: {i['name']}\n{i['skills']}\n")


# ###################################################################################################################
print("API - ##############################################################################################################################")
# API
import requests
# request არის მოთხოვნა, რომელიც აგზავნის მოთხოვნას რაღაც ინფორმაციის მიღებაზე და წამოღებაზე
#
url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url)
# request.get - ით ვგანზავნით მოთხოვნას რომ რაღაც მონაცემი წამოვიღოთ და მივიღოთ

print(response.status_code)
# print(response.json())
# if response.status_code == 200:
#     posts = response.json()
#     for post in posts:
#         print(post)

# status_code ნიშნავს თუკი რა სტატუსი აქვს ჩვენს გაგაზავნილ მოთხოვნას, და სტატუს კოდის მიხედვით ვიგებთ წარმატებით გაიგზავნა თუ არა მოთხოვნა
# status code 200 ნიშნავს რო წარმატებით გავაგზავნეთ მოთხოვნა


# ხოლო მონაცემის გასატანებლად ვიყენებთ request.post ბრძანებას
data = [
    {
        "user_ID" : 1,
        "title" : "<NAME>",
        "body" : "<NAME>",
    },
    {
        "user_ID" : 2,
        "title" : "<NAME>",
        "body" : "<NAME>",
    },
    {
        "user_ID" : 3,
        "title" : "<NAME>",
        "body" : "<NAME>",
    }
]
response = requests.post(url, json=data)

print(response.status_code)
# როგორც getს ასევე პოსტსაც აქვს სტატუს კოდი
# იმ შემთხვევაში თუ წარმატებით გავაგზავნეთ მონაცემი, სტატუს კოდი იქნება 201
print(response.json())

# put მეთოდი არის მონაცემის განახლება











































