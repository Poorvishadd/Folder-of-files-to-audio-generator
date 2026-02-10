# Import modules
from PIL import Image
from gtts import gTTS
import pytesseract
import os
import pygame
import time


# Set tesseract path (for Windows only)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

#intialize mixer safelty
def init_audio():
    try:
        pygame.mixer.init()
        return True
    except Exception as e:
        print(" Audio init failed:", e)
        return False
def play_audio(file_path):

    try:
        # Make sure mixer is initialized
        if not pygame.mixer.get_init():
            init_audio()

        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()

        # Wait until finished
        while pygame.mixer.music.get_busy():
            time.sleep(0.1)

    except Exception as e:
        print("Play error:", e)


def image_to_sound(image_path, output_name):

    try:
        # Open image
        open_image = Image.open(image_path)

        # OCR
        text = pytesseract.image_to_string(open_image)

        # Clean text
        text_file = " ".join(text.split())

        print(f"\nText from {image_path}:")
        print(text_file)

        if text_file.strip() == "":
            print("No text found. Skipping...")
            return

        # Text to speech
        sound = gTTS(text_file, lang="en")

        audio_file = f"{output_name}.mp3"
        sound.save(audio_file)

        print("Saved:", audio_file)

        # Play and wait
        print("Playing audio...")
        play_audio(audio_file)

    except Exception as bug:
        print("Error:", bug)


def process_folder(folder_path):

    image_extensions = (".jpg", ".jpeg", ".png", ".bmp", ".tiff")

    files = sorted(os.listdir(folder_path))  # sorted = in order

    count = 1

    for file in files:

        if file.lower().endswith(image_extensions):

            image_path = os.path.join(folder_path, file)

            output_name = f"audio_{count}"

            print(f"\nProcessing: {file}")

            image_to_sound(image_path, output_name)

            count += 1



if __name__ == "__main__":

    folder_path = r"D:\poorvi\speech to text\image"

    if os.path.exists(folder_path):

        process_folder(folder_path)

    else:
        print("Invalid folder path!")

    input("\nPress Enter to exit...")
