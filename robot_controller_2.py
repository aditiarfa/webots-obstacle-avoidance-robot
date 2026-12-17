
import os
from controller import Robot, Keyboard

robot = Robot()

keyboard = Keyboard()
keyboard.enable(32)

sensor_depan = robot.getDevice("distance_sensor_depan")
sensor_depan.enable(32)

sensor_depan_kanan = robot.getDevice("distance_sensor_depan_kanan")
sensor_depan_kanan.enable(32)

sensor_depan_kiri = robot.getDevice("distance_sensor_depan_kiri")
sensor_depan_kiri.enable(32)

sensor_roda_depan_kiri = robot.getDevice("distance_sensor_roda_depan_kiri")
sensor_roda_depan_kiri.enable(32)

sensor_roda_depan_kanan = robot.getDevice("distance_sensor_roda_depan_kanan")
sensor_roda_depan_kanan.enable(32)

sensor_belakang = robot.getDevice("distance_sensor_belakang")
sensor_belakang.enable(32)

sensor_belakang_kanan = robot.getDevice("distance_sensor_belakang_kanan")
sensor_belakang_kanan.enable(32)

sensor_belakang_kiri = robot.getDevice("distance_sensor_belakang_kiri")
sensor_belakang_kiri.enable(32)

sensor_roda_belakang_kiri = robot.getDevice("distance_sensor_roda_belakang_kiri")
sensor_roda_belakang_kiri.enable(32)

sensor_roda_belakang_kanan = robot.getDevice("distance_sensor_roda_belakang_kanan")
sensor_roda_belakang_kanan.enable(32)

wheel1 = robot.getDevice("wheel1")
wheel2 = robot.getDevice("wheel2")
wheel3 = robot.getDevice("wheel3")
wheel4 = robot.getDevice("wheel4")

wheels = [wheel1, wheel2, wheel3, wheel4]

for wheel in wheels:
    wheel.setPosition(float("inf"))
    wheel.setVelocity(0)

gerakan = "berhenti"

while robot.step(32) != -1:

    key = keyboard.getKey()

    jarak_depan = sensor_depan.getValue()
    jarak_depan_kanan = sensor_depan_kanan.getValue()
    jarak_depan_kiri = sensor_depan_kiri.getValue()
    jarak_roda_depan_kanan = sensor_roda_depan_kanan.getValue()
    jarak_roda_depan_kiri = sensor_roda_depan_kiri.getValue()

    jarak_belakang = sensor_belakang.getValue()
    jarak_belakang_kanan = sensor_belakang_kanan.getValue()
    jarak_belakang_kiri = sensor_belakang_kiri.getValue()
    jarak_roda_belakang_kanan = sensor_roda_belakang_kanan.getValue()
    jarak_roda_belakang_kiri = sensor_roda_belakang_kiri.getValue()

    os.system("cls")

    print("===== MONITOR SENSOR ROBOT =====")
    print(f"Depan                 : {jarak_depan:.2f}")
    print(f"Depan Kanan           : {jarak_depan_kanan:.2f}")
    print(f"Depan Kiri            : {jarak_depan_kiri:.2f}")
    print(f"Roda Depan Kanan      : {jarak_roda_depan_kanan:.2f}")
    print(f"Roda Depan Kiri       : {jarak_roda_depan_kiri:.2f}")
    print(f"Belakang              : {jarak_belakang:.2f}")
    print(f"Belakang Kanan        : {jarak_belakang_kanan:.2f}")
    print(f"Belakang Kiri         : {jarak_belakang_kiri:.2f}")
    print(f"Roda Belakang Kanan   : {jarak_roda_belakang_kanan:.2f}")
    print(f"Roda Belakang Kiri    : {jarak_roda_belakang_kiri:.2f}")
    print("================================")

    if key == 87:  # W - maju
        gerakan = "maju"

    elif key == 83:  # S - mundur
        gerakan = "mundur"

    elif key == 65:  # A - kiri
        gerakan = "kiri"

    elif key == 68:  # D - kanan
        gerakan = "kanan"

    elif key == 67:  # C - berhenti
        gerakan = "berhenti"

    if gerakan == "maju":

        if (
            jarak_depan < 900
            or jarak_depan_kanan < 900
            or jarak_depan_kiri < 900
            or jarak_roda_depan_kanan < 900
            or jarak_roda_depan_kiri < 900
        ):
            for wheel in wheels:
                wheel.setVelocity(0)
        else:
            for wheel in wheels:
                wheel.setVelocity(10.0)

    elif gerakan == "mundur":

        if (
            jarak_belakang < 900
            or jarak_belakang_kanan < 900
            or jarak_belakang_kiri < 900
            or jarak_roda_belakang_kanan < 900
            or jarak_roda_belakang_kiri < 900
        ):
            for wheel in wheels:
                wheel.setVelocity(0)
        else:
            for wheel in wheels:
                wheel.setVelocity(-5.0)

    elif gerakan == "kanan":

        if jarak_roda_belakang_kanan < 900:
            wheel1.setVelocity(-5.0)
            wheel2.setVelocity(5.0)
            wheel3.setVelocity(-5.0)
            wheel4.setVelocity(0)
        else:
            wheel1.setVelocity(-5.0)
            wheel2.setVelocity(5.0)
            wheel3.setVelocity(-5.0)
            wheel4.setVelocity(5.0)

    elif gerakan == "kiri":

        if jarak_roda_belakang_kiri < 900:
            wheel1.setVelocity(5.0)
            wheel2.setVelocity(-5.0)
            wheel3.setVelocity(0)
            wheel4.setVelocity(-5.0)
        else:
            wheel1.setVelocity(5.0)
            wheel2.setVelocity(-5.0)
            wheel3.setVelocity(5.0)
            wheel4.setVelocity(-5.0)

    elif gerakan == "berhenti":

        for wheel in wheels:
            wheel.setVelocity(0)
