import mediapipe as mp

print("MediaPipe module:", mp)
print("Location:", mp.__file__)
print("Version:", getattr(mp, "__version__", "Unknown"))
print("Has solutions:", hasattr(mp, "solutions"))
print(dir(mp.solutions))