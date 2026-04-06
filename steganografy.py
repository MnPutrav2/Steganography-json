from PIL import Image

class Steganography:

    def encode(image_path, message, output_path):
        img = Image.open(image_path).convert("RGB")
        encode = img.copy()
        pixels = encode.load()

        message_length = len(message)
        binary_length = format(message_length, '032b')
        binary_message = ''.join(format(ord(c), '08b') for c in message)
        full_data = binary_length + binary_message
        data_index = 0
        width, height = img.size

        for y in range(height):
            for x in range(width):
                r, g, b = pixels[x, y]

                if data_index < len(full_data):
                    r = (r & ~1) | int(full_data[data_index])
                    data_index += 1
                if data_index < len(full_data):
                    g = (g & ~1) | int(full_data[data_index])
                    data_index += 1
                if data_index < len(full_data):
                    b = (b & ~1) | int(full_data[data_index])
                    data_index += 1

                pixels[x, y] = (r, g, b)
        
        print("Encode success")
        encode.save(output_path)

    def decode(image_path):
        img = Image.open(image_path)
        pixels = img.load()
        width, height = img.size
        binary_data = ""

        for y in range(height):
            for x in range(width):
                r, g, b = pixels[x, y]
                binary_data += str(r & 1)
                binary_data += str(g & 1)
                binary_data += str(b & 1)

        message_length = int(binary_data[:32], 2)
        binary_message = binary_data[32:32 + (message_length * 8)]
        message = ""
        for i in range(0, len(binary_message), 8):
            byte = binary_message[i:i+8]
            message += chr(int(byte, 2))

        return message