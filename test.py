import json

data = {
    "Name": "Alice",
    "Age": 30,
    "Skills": ["Python", "Data Analysis"]
}
with open('example.json', mode='w', encoding='utf-8') as file:
    json.dump(obj=data,
              fp=file,
              indent=4
              )
