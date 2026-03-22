import pygame
import sys

def main():
    pygame.init()
    pygame.joystick.init()

    if pygame.joystick.get_count() == 0:
        print("No joystick connected!")
        return

    # Initialize the first joystick
    joystick = pygame.joystick.Joystick(0)
    joystick.init()

    print(f"--- Joystick Tester Started ---")
    print(f"Controller Name: {joystick.get_name()}")
    print(f"Number of buttons: {joystick.get_numbuttons()}")
    print("Press any button to see its ID (Ctrl+C to quit)...")

    try:
        while True:
            for event in pygame.event.get():
                # Detect Button Press
                if event.type == pygame.JOYBUTTONDOWN:
                    print(f"Button Pressed: {event.button}")

                # Detect Button Release
                if event.type == pygame.JOYBUTTONUP:
                    print(f"Button Released: {event.button}")

                # Detect Axis Movement (L-Stick, R-Stick, Triggers)
                if event.type == pygame.JOYAXISMOTION:
                    if abs(event.value) > 0.1: # Small deadzone
                        print(f"Axis {event.axis} moved to {event.value:.2f}")

    except KeyboardInterrupt:
        print("\nExiting...")
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    main()