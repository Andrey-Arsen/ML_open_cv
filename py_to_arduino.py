import serial
import time

port = "COM5"  # Убедись, что этот порт правильный!
baudrate = 9600

try:
    arduino = serial.Serial(port, baudrate, timeout=1)
    time.sleep(2)  # Ждем, пока Arduino загрузится
    print("Соединение с Arduino установлено!")
    
    while True:
        command = input("Введите команду (ON/OFF): ").strip().upper()
        if command in ["ON", "OFF"]:
            arduino.write((command + "\n").encode())  # Отправляем команду
            time.sleep(0.5)  # Ждем ответа
            response = arduino.readline().decode().strip()
            print("Ответ от Arduino:", response)
        else:
            print("Некорректная команда! Введите ON или OFF.")

except serial.SerialException as e:
    print(f"Ошибка: {e}")
