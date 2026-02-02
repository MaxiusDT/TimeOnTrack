import speech_recognition as sr

# Liste tous les microphones disponibles et affiche leur nom avec leur index
for index, name in enumerate(sr.Microphone.list_microphone_names()):
    print(f"Microphone with name \"{name}\" found for `Microphone(device_index={index})`")

# Initialisation de l'outil de reconnaissance vocale
recognizer = sr.Recognizer()

# Utilisez l'index du microphone que vous souhaitez utiliser
mic_index = int(input("Enter the device index of the microphone you want to use: "))

# Utilisation du microphone sélectionné
with sr.Microphone(device_index=mic_index) as source:
    print("Adjusting for ambient noise... Please wait.")
    recognizer.adjust_for_ambient_noise(source)

    print("Listening...")
    audio = recognizer.listen(source)

    try:
        # Reconnaissance de la parole
        print("Recognizing...")
        text = recognizer.recognize_google(audio, language="fr-FR")
        print(f"Vous avez dit : {text}")
    except sr.UnknownValueError:
        print("Google Speech Recognition n'a pas pu comprendre l'audio.")
    except sr.RequestError as e:
        print(f"Erreur de service Google Speech Recognition; {e}")