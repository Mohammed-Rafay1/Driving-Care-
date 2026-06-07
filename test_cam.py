import cv2

def main():
    # Force index 0 since we know it's working
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    
    # Set resolution
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    print("Live stream started! Press 'q' on your keyboard to close the window.")

    while True:
        ret, frame = cap.read()
        
        if not ret:
            print("Error: Failed to grab frame.")
            break
            
        # Flip the frame so it acts like a mirror
        frame = cv2.flip(frame, 1)

        # Display the resulting frame in an OpenCV window
        cv2.imshow("Live Camera Feed", frame)

        # Wait 1 millisecond for any key press. If 'q' is pressed, break the loop
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Clean up and release the camera when finished
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
