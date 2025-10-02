# Troubleshooting Guide - Virtual Air Drawing

## Common Issues and Solutions

### 1. Drawing/Erasing Not Working Properly

**Problem**: The drawing or erasing functionality doesn't respond as expected.

**Solutions**:
- Ensure good lighting conditions - the camera needs to clearly see your hands
- Position your hand within 1-2 feet of the camera
- Make sure there's enough contrast between your hand and the background
- Keep your hand steady when selecting modes
- Use the current `virtual_draw.py` version which has improved functionality

### 2. Mode Selection Not Working

**Problem**: The hand isn't properly switching between drawing and erasing modes.

**Solutions**:
- Show fingers clearly and hold the position for 1-2 seconds
- For 1 finger: Show only your index finger (keep others closed)
- For 2 fingers: Show index and middle fingers (keep others closed)
- For stopping: Show 3 or more fingers
- Check that the on-screen display shows the correct finger count

### 3. Brush, Color, Save, Clear Functions Not Working

**Problem**: Keyboard controls (n, b, s, c) don't respond.

**Solutions**:
- Make sure the application window is focused (click on it)
- Use the current `virtual_draw.py` version which has improved keyboard handling
- Press keys firmly and wait a moment between presses
- Check console for feedback messages

### 4. Not Enough Drawing Space

**Problem**: The canvas area is too small for comfortable drawing.

**Solutions**:
- The current version provides a large 1280x720 resolution canvas
- Extended drawing area for more creative space

### 5. Camera Not Opening

**Problem**: The application shows "Error: Could not open webcam"

**Solutions**:
- Check that your webcam is properly connected
- Close other applications using the webcam
- Try running the application as administrator
- Check camera permissions in your system settings

### 6. Poor Hand Detection

**Problem**: Hands are not being detected consistently.

**Solutions**:
- Ensure good lighting - avoid backlighting
- Position your hand so the palm is visible to the camera
- Remove gloves or anything that might obscure your hands
- Try adjusting the `min_detection_confidence` parameter in the code (lower values = more sensitive)

### 7. Application Crashes or Freezes

**Problem**: The application stops responding or crashes.

**Solutions**:
- Close other resource-intensive applications
- Restart the application
- Check that you have the required dependencies installed:
  ```
  pip install opencv-python mediapipe numpy
  ```

## Current Version Features

The current `virtual_draw.py` version includes:
- Improved keyboard handling
- Better finger counting logic
- More stable mode switching
- Clearer visual feedback
- Console feedback for all operations
- Larger 1280x720 canvas with extended drawing area

## Usage Tips

1. **Best Results**:
   - Use in a well-lit room
   - Wear clothing that contrasts with your skin tone
   - Position the camera at eye level
   - Keep hands within the camera's focus range

2. **Mode Selection**:
   - Hold finger positions for 1-2 seconds for reliable detection
   - Watch the on-screen finger count display
   - Switch modes only when not actively drawing

3. **Drawing Technique**:
   - Move your finger smoothly and steadily
   - Don't move too quickly or the line may be broken
   - Keep your hand in the camera's view
   - Take advantage of the larger canvas area

4. **Keyboard Controls**:
   - Click on the application window to ensure it's focused
   - Press keys firmly and wait for feedback
   - Check console for confirmation messages

5. **Troubleshooting Steps**:
   - Test one feature at a time
   - Check the console for error messages
   - Try different lighting conditions

## Contact Support

If you continue to experience issues:
1. Check that all dependencies are properly installed
2. Ensure your Python version is 3.7 or higher
3. Try running the application from the command line to see detailed error messages
4. Verify that your webcam works with other applications