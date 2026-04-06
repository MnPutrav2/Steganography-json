from steganografy import Steganography
import json

def encode(payload, input, output):
    with open(payload, 'r', encoding='utf-8') as file:
        data = json.load(file)

    json_string = json.dumps(data)
    Steganography.encode(input, json_string, output)

def decode(output):
    payload = Steganography.decode(output)
    data = json.loads(payload)

    with open("out.json", "w") as file:
        json_string = json.dumps(data, indent=4)
        file.write(json_string)

# MAIN

ty = input("Enter selected [insert data = i, get data = g] : ")
match ty:
    case "i":
        payload = input("Input path data : ")
        target = input("Input path target image : ")
        output = input("Input path output : ")
        encode(payload, target, output)

    case "g":
        output = input("Input path image : ")
        decode(output)

    case _:
        print("Invalid command")