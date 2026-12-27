# Q4. Smart Device System
# Implement multiple inheritance: Camera captures photos, MusicPlayer plays
# songs, and SmartPhone inherits both and has its own method to make calls.
# Create one smartphone and access all three functionalities.

class Camera:
    def capture_photo(self):
        print("Photo captured successfully.")

class MusicPlayer:
    def play_song(self, song):
        print("Playing:", song)

class SmartPhone(Camera, MusicPlayer):
    def make_call(self, number):
        print("Calling:", number)

phone = SmartPhone()
phone.capture_photo()
phone.play_song("Believer")
phone.make_call("9876543210")