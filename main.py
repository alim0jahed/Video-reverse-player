import cv2 as cv

path = input("Enter video path: ")

video = cv.VideoCapture(path)
flag, frame = video.read()
counter = 0
frames = []

while flag:
    cv.imwrite(f'Video frames/sample video/frame{counter}.jpg', frame)
    frames.append(frame)
    flag, frame = video.read
    counter += 1

frames.pop()
frames.reverse()

for f in frames:
     cv.imshow('Video', f)
     if cv.waitKey(1) and 0xFF == ord('q'):
         break

video.release()
cv.destroyAllWindows()