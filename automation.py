#all the libraries we are using 
import speech_recognition as sr #voice to text 
import pyttsx3 #text to voice (for assistant)
import time #use this for delays, like giving the computer a moment to process things.


engine = pyttsx3.init() #This line starts the Text-to-Speech engine.
voices = engine.getProperty('voices') # gets a list of all the different voices installed on your computer.
engine.setProperty('voice', voices[0].id) # You can use voices[1].id for a female voice (This line sets the voice that JARVIS will use.)


def speak(audio): #Function to make the assistant speak. 
    print(f"JARVIS: {audio}") #The script will replace this with whatever text is stored in the audio variable.
    engine.say(audio)
    engine.runAndWait() 