# {"handle":"black-panther","title":"Black Panther","imageName":
#     "https://www.hobbydb.com/processed_uploads/catalog_item_photo/catalog_item_photo/image/897627/Black_Panther_Shirts_and_Jackets_0490e751-49fc-42a3-bf83-d59d3acd753e_large.jpg",
#  "series":["Pop! Tees & Apparel","Funko Target Exclusives"]},
import json





def get_funkos(prompt: str):
    file = open("funko_pop.json")

    data = json.load(file)

    result = []

    counter = 0

    for i in data:
        if counter == 25:
            break
        if str(i["title"].lower()).__contains__(prompt.lower()):
            result.append(i)
            counter += 1
    return result


if __name__ == '__main__':
    for i in get_funkos("ben"):
        print(i)
