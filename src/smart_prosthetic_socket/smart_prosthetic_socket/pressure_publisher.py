
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray
import msvcrt


class PressurePublisher(Node):

    def __init__(self):
        super().__init__('pressure_publisher')

        self.publisher = self.create_publisher(
            Float32MultiArray, '/socket_pressure', 10
        )

        self.pressures = [25.0, 30.0, 28.0, 32.0]
        self.positions = ['Depan', 'Belakang', 'Kiri', 'Kanan']
        self.selected = 0
        self.quit_requested = False

        self.timer = self.create_timer(0.2, self.publish_data)

        print("\n=== SMART PROSTHETIC SOCKET MONITORING ===")
        print("1 : Pilih sensor depan")
        print("2 : Pilih sensor belakang")
        print("3 : Pilih sensor kiri")
        print("4 : Pilih sensor kanan")
        print("W : Tambah nilai sensor")
        print("S : Kurangi nilai sensor")
        print("R : Reset")
        print("Q : Keluar")

        self.show_data()

    def publish_data(self):

        if msvcrt.kbhit():
            key = msvcrt.getwch().lower()

            if key in ['1', '2', '3', '4']:
                self.selected = int(key) - 1

            elif key == 'w':
                self.pressures[self.selected] = min(
                    100.0, self.pressures[self.selected] + 5.0
                )

            elif key == 's':
                self.pressures[self.selected] = max(
                    0.0, self.pressures[self.selected] - 5.0
                )

            elif key == 'r':
                self.pressures = [25.0, 30.0, 28.0, 32.0]

            elif key == 'q':
                self.quit_requested = True

            self.show_data()

        msg = Float32MultiArray()
        msg.data = self.pressures.copy()
        self.publisher.publish(msg)

    def show_data(self):
        print("\nSensor dipilih:", self.positions[self.selected])
        print("Depan   :", self.pressures[0])
        print("Belakang:", self.pressures[1])
        print("Kiri    :", self.pressures[2])
        print("Kanan   :", self.pressures[3])


def main(args=None):
    rclpy.init(args=args)
    node = PressurePublisher()

    try:
        while rclpy.ok() and not node.quit_requested:
            rclpy.spin_once(node, timeout_sec=0.1)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()