ticket: dict = {
"route": "Kandy",
"seats": 3,
"fare": 450,
}



documents: list[dict] = [

    {
        "id" : 1,
        "title": "First Document",
        "body": "Today is an amazing day.",
    },

    {
            "id" : 2,
            "title": "Today I was laid off",
            "body": "Today is the worst day.",
        },
]

#title of the second doc
print(documents[1]["title"])

#change the id of first doc to 3
documents[0]["id"] = 3
print(documents)
