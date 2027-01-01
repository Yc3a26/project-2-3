Video link: [https://youtube.com/shorts/D6zt7h29wvw?is=S-PNBX92irKvwbDm](https://youtube.com/shorts/6UVnECvq1Tw?is=c_3kCjyIIONU9_yu)

Project Summary：
I made an interactive installation inspired by the magic mirror in Snow White. Visitors say their name and ask, “What do I need today?” I used Whisper to turn speech into text and Python to send each name to TouchDesigner. A projector shows a matching outfit on the visitor’s body. When visitors come closer, three lights inside an apple turn on. They also discover that a friend or family member wrote the message behind their outfit. I used an Arduino and an ultrasonic sensor to control the lights. Next, I want the projected sleeves to move when visitors wave.

What I Did

I made an interactive installation called Mirror, Mirror, Be Kind. In Snow White, the Queen asks her magic mirror, “Who is the fairest of them all?” I wanted to ask the mirror a different question: “What do I need today?”
I made the opening animation in TouchDesigner and set up an eye on the screen to follow visitors as they move. I connected voice control to the animation so the mirror could respond when visitors said their names.
I chose one of four symbols and a matching outfit for each person based on a message from a friend or family member. I adjusted the size and position of each outfit so it could be projected onto the visitor’s body. I left out the mirror itself to give visitors a reason to ask someone nearby, “What am I wearing?”
With Alice’s help, I used an ultrasonic sensor and an Arduino to make three lights inside the apple turn on when someone came close.
At first, visitors may think AI knows what they need. When they step closer, they can read the message behind their outfit and discover who gave them the answer.

How I Used AI

Alice suggested using Whisper for voice control. ChatGPT taught me how to write a Python script that uses Whisper to turn speech into text. The script finds the visitor’s name and sends it to TouchDesigner using OSC.
ChatGPT also showed me how to link voice control to the visuals in TouchDesigner. When visitors say their names, the mirror shows the symbol, outfit and message I chose for each person.
ChatGPT taught me how to start the script in Terminal on my Mac. I also used it to translate some words from Chinese into English.

How to Run the Project

1. Install TouchDesigner and Python 3 on your Mac.
2. Open final mirror 1.toe in TouchDesigner.
3. Open the Voice control folder and double-click start_mirror.command. If it doesn’t open, type zsh followed by a space in Terminal, drag start_mirror.command into Terminal and press Enter.
4. The first time you run the script, wait for the downloads to finish. Allow camera and microphone access when asked.
5. When you see “Listening” in Terminal, say “Mirror, Mirror, I am XXX（eg. Cecilia). What do I need today?”
Keep TouchDesigner and Terminal open while you use the mirror.

Tools and Dependencies

TouchDesigner: I used it to create the animations and show each visitor’s symbol, outfit and message.
Python 3: Runs the voice control script.
Whisper AI (faster-whisper): Turns speech into text so the script can find the visitor’s name.
sounddevice and NumPy: Record and prepare the audio for Whisper.
MediaPipe: Tracks the visitor’s face so the eye on the screen follows them.
Arduino and the Ultrasonic library: Measure how close visitors are to the apple and control the three lights inside it.
Webcam and microphone: Capture the visitor’s movements and voice.
Projector: Projects the outfit onto the visitor.

File Index

final.mirror.1.toe: The main TouchDesigner project. Download it from Releases.
Voice control/start_mirror.command: Starts voice control and installs the Python packages the first time you run it.
Voice control/mirror_voice.py: Finds the visitor’s name in the speech and sends it to TouchDesigner.
picture/ and MagicMirror/picture/: Images used in the project.
Magic-Apple.blend: The 3D model of the apple.
sketch_dec8a/sketch_dec8a.ino: Turns the three lights inside the apple on and off based on how close the visitor is.
UltrasonicDisplayOnTerm/UltrasonicDisplayOnTerm.ino: Test code that shows the distance measured by the sensor.
