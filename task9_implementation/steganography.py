
from PIL import Image
import math

def embed_message(image_path, message, output_path):
    image = Image.open(image_path).convert("RGB")
    pixels = list(image.getdata())

    # Add a 32-bit message-length header.
    data = message.encode("utf-8")
    bits = ''.join(format(byte, '08b') for byte in len(data).to_bytes(4, 'big'))
    bits += ''.join(format(byte, '08b') for byte in data)

    capacity = len(pixels) * 3
    if len(bits) > capacity:
        raise ValueError("Message is too large for this image.")

    new_pixels = []
    bit_index = 0

    for pixel in pixels:
        channels = list(pixel)
        for i in range(3):
            if bit_index < len(bits):
                channels[i] = (channels[i] & 254) | int(bits[bit_index])
                bit_index += 1
        new_pixels.append(tuple(channels))

    output = Image.new("RGB", image.size)
    output.putdata(new_pixels)
    output.save(output_path, format="PNG")

    return {
        "width": image.width,
        "height": image.height,
        "capacity_bytes": len(pixels) * 3 // 8,
        "message_bytes": len(data),
        "bits_embedded": len(bits)
    }


def extract_message(image_path):
    image = Image.open(image_path).convert("RGB")
    bits = ''

    for pixel in image.getdata():
        for channel in pixel:
            bits += str(channel & 1)

    # Read the 32-bit message-length header.
    message_length = int(bits[:32], 2)
    message_bits = bits[32:32 + message_length * 8]

    if len(message_bits) != message_length * 8:
        raise ValueError("Incomplete hidden message.")

    message_bytes = bytes(
        int(message_bits[i:i + 8], 2)
        for i in range(0, len(message_bits), 8)
    )

    return message_bytes.decode("utf-8")


def calculate_psnr(original_path, modified_path):
    original = Image.open(original_path).convert("RGB")
    modified = Image.open(modified_path).convert("RGB")

    if original.size != modified.size:
        raise ValueError("Images must have the same dimensions.")

    original_pixels = list(original.getdata())
    modified_pixels = list(modified.getdata())

    squared_error = sum(
        (a - b) ** 2
        for p1, p2 in zip(original_pixels, modified_pixels)
        for a, b in zip(p1, p2)
    )

    mse = squared_error / (len(original_pixels) * 3)

    if mse == 0:
        return float("inf")

    return 10 * math.log10((255 ** 2) / mse)


if __name__ == "__main__":
    print("LSB Steganography module ready.")
