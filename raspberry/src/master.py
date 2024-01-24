import serial, json, time, sqlite3
from datetime import datetime

PORT    = '/dev/ttyUSB0'
BAUD    = 9600
DB_FILE = 'sensors.db'

def init_db(conn):
    conn.execute('''CREATE TABLE IF NOT EXISTS readings
        (id INTEGER PRIMARY KEY, temp REAL, hum REAL, light INTEGER, ts TEXT)''')
    conn.commit()

def read_sensor(ser):
    ser.write(b'READ\n')
    time.sleep(0.5)
    line = ser.readline().decode().strip()
    return json.loads(line) if line else None

def main():
    conn = sqlite3.connect(DB_FILE)
    init_db(conn)
    try:
        ser = serial.Serial(PORT, BAUD, timeout=2)
        print(f"Connecté à Arduino sur {PORT}")
        while True:
            data = read_sensor(ser)
            if data:
                ts = datetime.now().isoformat()
                conn.execute('INSERT INTO readings(temp,hum,light,ts) VALUES(?,?,?,?)',
                             (data.get('temp'), data.get('hum'), data.get('light'), ts))
                conn.commit()
                print(f"[{ts}] T={data.get('temp')}°C H={data.get('hum')}% L={data.get('light')}")
            time.sleep(5)
    except serial.SerialException as e:
        print(f"Erreur série : {e}")
    finally:
        conn.close()

if __name__ == '__main__':
    main()
