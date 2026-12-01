def on_gesture_shake():
    # Efecto visual de lanzamiento antes de mostrar el resultado
    basic.show_icon(IconNames.SMALL_DIAMOND)
    basic.pause(150)
    basic.show_icon(IconNames.DIAMOND)
    basic.pause(150)
    
    # Elige un número al azar entre 1 y 6
    numero = randint(1, 6)
    
    if numero == 1:
        basic.show_leds("""
            . . . . .
            . . . . .
            . . # . .
            . . . . .
            . . . . .
            """)
    elif numero == 2:
        basic.show_leds("""
            . . . . .
            . # . . .
            . . . . .
            . . . # .
            . . . . .
            """)
    elif numero == 3:
        basic.show_leds("""
            # . . . .
            . . . . .
            . . # . .
            . . . . .
            . . . . #
            """)
    elif numero == 4:
        basic.show_leds("""
            . . . . .
            . # . # .
            . . . . .
            . # . # .
            . . . . .
            """)
    elif numero == 5:
        basic.show_leds("""
            # . . . #
            . . . . .
            . . # . .
            . . . . .
            # . . . #
            """)
    else:
        basic.show_leds("""
            . # . # .
            . . . . .
            . # . # .
            . . . . .
            . # . # .
            """)

# Activa el dado al agitar o presionar el botón A
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
input.on_button_pressed(Button.A, on_gesture_shake)

# Mensaje inicial en pantalla
basic.show_string("?")
