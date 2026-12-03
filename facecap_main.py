import cv2

cam = cv2.VideoCapture(0)

if not cam.isOpened():
    print("Cannot open camera")
    exit()

img_cnt = 0

while True:
    ret, frame = cam.read()
    if not ret:
        print("Failed to grab frame")
        break

    cv2.imshow("Camera", frame)

    key = cv2.waitKey(1)

    if key == ord('k') or key == ord('K'):
        print("K key pressed, closing...")
        break

    elif key % 256 == 32:  # Space bar
        img_name = "opencv_frame_{}.png".format(img_cnt)
        cv2.imwrite(img_name, frame)
        print(f"{img_name} taken!")
        img_cnt += 1

cam.release()
cv2.destroyAllWindows()
