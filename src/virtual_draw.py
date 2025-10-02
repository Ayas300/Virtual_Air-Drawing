import cv2
import mediapipe as mp
import numpy as np
import os

# Initialize mediapipe hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.5
)
mp_draw = mp.solutions.drawing_utils

# Open webcam
cap = cv2.VideoCapture(0)

# Check if webcam is opened
if not cap.isOpened():
    print("Error: Could not open webcam")
    exit()

# Set a larger resolution for more drawing space
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

# Store previous fingertip position
prev_x, prev_y = 0, 0

# Create a blank canvas (larger size)
canvas = None

# Modes
MODE_DRAW = 0
MODE_ERASE = 1
MODE_STOP = 2
current_mode = MODE_STOP

# Drawing state
is_drawing = False

# Colors (BGR format)
colors = [
    (255, 0, 0),    # Blue
    (0, 255, 0),    # Green
    (0, 0, 255),    # Red
    (255, 255, 0),  # Cyan
    (255, 0, 255),  # Magenta
    (0, 255, 255)   # Yellow
]
current_color_index = 0
draw_color = colors[current_color_index]

# Brush sizes
brush_sizes = [5, 10, 15, 20, 25, 30]
current_brush_index = 0
brush_thickness = brush_sizes[current_brush_index]

# Save counter
save_counter = 0

# Drawing area boundaries (to leave space for UI)
UI_HEIGHT = 250  # pixels reserved for UI at the bottom

def count_fingers(hand_landmarks):
    """Count the number of raised fingers"""
    if not hand_landmarks:
        return 0
    
    fingers = []
    
    # Thumb - check if thumb tip is to the left of thumb ip (for right hand)
    fingers.append(hand_landmarks.landmark[4].x < hand_landmarks.landmark[3].x)
    
    # Index finger - tip is above pip
    fingers.append(hand_landmarks.landmark[8].y < hand_landmarks.landmark[6].y)
    
    # Middle finger - tip is above pip
    fingers.append(hand_landmarks.landmark[12].y < hand_landmarks.landmark[10].y)
    
    # Ring finger - tip is above pip
    fingers.append(hand_landmarks.landmark[16].y < hand_landmarks.landmark[14].y)
    
    # Pinky - tip is above pip
    fingers.append(hand_landmarks.landmark[20].y < hand_landmarks.landmark[18].y)
    
    return sum(fingers)

print("Virtual Drawing Application - Large Canvas Version")
print("Instructions:")
print("- Show 1 finger to enter DRAWING mode")
print("- Show 2 fingers to enter ERASING mode")
print("- Show 3 or more fingers to STOP drawing/erasing")
print("- Press 'c' to clear the canvas")
print("- Press 'n' to change color")
print("- Press 'b' to change brush size")
print("- Press 's' to save drawing")
print("- Press 'Esc' to exit")
print("- You now have a larger canvas area for drawing!")

while True:
    success, img = cap.read()
    if not success:
        print("Error: Failed to capture image")
        break

    img = cv2.flip(img, 1)  # Mirror the image
    
    # Create a larger canvas if not already created
    if canvas is None:
        # Create canvas with extra space at the bottom for UI
        canvas_height = img.shape[0] + UI_HEIGHT
        canvas = np.zeros((canvas_height, img.shape[1], 3), dtype=np.uint8)
        print(f"Canvas size: {img.shape[1]} x {canvas_height} pixels")

    # Convert image to RGB for mediapipe
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    # Process hand
    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            # Draw hand landmarks
            mp_draw.draw_landmarks(img, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
            h, w, c = img.shape
            finger_count = count_fingers(hand_landmarks)
            
            # Display finger count
            cv2.putText(img, f"Fingers: {finger_count}", (10, 150), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            
            # Mode selection based on finger count
            if finger_count == 1:
                current_mode = MODE_DRAW
                is_drawing = True
            elif finger_count == 2:
                current_mode = MODE_ERASE
                is_drawing = True
            elif finger_count >= 3:
                current_mode = MODE_STOP
                is_drawing = False
                # Reset previous position when stopping
                prev_x, prev_y = 0, 0
            
            # Get index fingertip (landmark 8) for drawing position
            index_x = int(hand_landmarks.landmark[8].x * w)
            index_y = int(hand_landmarks.landmark[8].y * h)
            
            # Draw circle at fingertip for visualization
            if is_drawing and current_mode == MODE_DRAW:
                cv2.circle(img, (index_x, index_y), brush_thickness // 2, draw_color, cv2.FILLED)
                
                # Draw line from previous point to current point if we have previous position
                if prev_x != 0 and prev_y != 0:
                    # Adjust y position for canvas (add some offset if needed)
                    cv2.line(canvas, (prev_x, prev_y), (index_x, index_y), draw_color, brush_thickness)
                
                prev_x, prev_y = index_x, index_y
            elif is_drawing and current_mode == MODE_ERASE:
                # Erase with larger circle
                cv2.circle(img, (index_x, index_y), brush_thickness, (255, 255, 255), cv2.FILLED)
                cv2.circle(canvas, (index_x, index_y), brush_thickness, (0, 0, 0), cv2.FILLED)
                prev_x, prev_y = index_x, index_y
            else:
                # Reset previous position when not drawing
                prev_x, prev_y = 0, 0
    else:
        # Reset when no hand is detected
        current_mode = MODE_STOP
        is_drawing = False
        prev_x, prev_y = 0, 0

    # Overlay canvas on camera feed
    # Create a combined image with canvas and camera feed
    combined_img = np.zeros((canvas.shape[0], canvas.shape[1], 3), dtype=np.uint8)
    
    # Copy camera feed to top part of combined image
    combined_img[:img.shape[0], :img.shape[1]] = img
    
    # Overlay drawing canvas
    cv2.addWeighted(combined_img, 0.7, canvas, 0.8, 0, combined_img)
    
    # Add UI elements to the bottom part
    ui_start_y = img.shape[0]
    ui_end_y = canvas.shape[0]
    
    # Add instructions and status to the UI area
    cv2.putText(combined_img, "Show fingers to control mode", (10, ui_start_y + 30), 
               cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    cv2.putText(combined_img, "Press 'c' clear, 'n' color, 'b' brush, 's' save, 'Esc' exit", (10, ui_start_y + 60), 
               cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 1)
    
    # Show current mode
    if current_mode == MODE_DRAW:
        cv2.putText(combined_img, "MODE: DRAWING", (10, ui_start_y + 90), cv2.FONT_HERSHEY_SIMPLEX, 0.7, draw_color, 2)
    elif current_mode == MODE_ERASE:
        cv2.putText(combined_img, "MODE: ERASING", (10, ui_start_y + 90), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    else:
        cv2.putText(combined_img, "MODE: STOPPED", (10, ui_start_y + 90), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (128, 128, 128), 2)
    
    # Show current color and brush size
    color_text = f"Color: {['Blue', 'Green', 'Red', 'Cyan', 'Magenta', 'Yellow'][current_color_index]}"
    cv2.putText(combined_img, color_text, (10, ui_start_y + 120), cv2.FONT_HERSHEY_SIMPLEX, 0.6, draw_color, 2)
    cv2.putText(combined_img, f"Brush: {brush_thickness}px", (10, ui_start_y + 150), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    
    # Show canvas size info
    cv2.putText(combined_img, f"Canvas: {canvas.shape[1]} x {canvas.shape[0]} pixels", (10, ui_start_y + 180), 
               cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)

    cv2.imshow("Virtual Drawing - Large Canvas Version", combined_img)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('c'):   # Press 'c' to clear
        canvas = np.zeros((canvas.shape[0], canvas.shape[1], 3), dtype=np.uint8)  # Clear canvas
        prev_x, prev_y = 0, 0
        print("Canvas cleared")
    elif key == ord('n'):  # Press 'n' to change color
        current_color_index = (current_color_index + 1) % len(colors)
        draw_color = colors[current_color_index]
        print(f"Color changed to {['Blue', 'Green', 'Red', 'Cyan', 'Magenta', 'Yellow'][current_color_index]}")
    elif key == ord('b'):  # Press 'b' to change brush size
        current_brush_index = (current_brush_index + 1) % len(brush_sizes)
        brush_thickness = brush_sizes[current_brush_index]
        print(f"Brush size changed to {brush_thickness}px")
    elif key == ord('s'):  # Press 's' to save drawing
        save_counter += 1
        filename = f"drawing_{save_counter}.png"
        # Save only the drawing part (excluding UI area)
        drawing_part = canvas[:img.shape[0], :]
        cv2.imwrite(filename, drawing_part)
        print(f"Drawing saved as {filename}")
    elif key == 27:       # Press 'Esc' to exit
        break

# Release resources
cap.release()
cv2.destroyAllWindows()
print("Application closed")