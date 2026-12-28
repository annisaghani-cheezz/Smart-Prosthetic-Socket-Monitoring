
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray
import tkinter as tk
import time


class PressureSubscriber(Node):

    def __init__(self, root):
        super().__init__('pressure_subscriber')

        self.root = root
        self.root.title("Smart Prosthetic Socket Monitoring")
        self.root.geometry("600x600")
        self.root.configure(bg="#F1F5F9")

        self.last_received = None

        self.subscription = self.create_subscription(
            Float32MultiArray,
            '/socket_pressure',
            self.listener_callback,
            10
        )

        tk.Label(
            root,
            text="SMART PROSTHETIC SOCKET",
            font=("Arial", 18, "bold"),
            bg="#F1F5F9",
            fg="#1E293B"
        ).pack(pady=(20, 5))

        tk.Label(
            root,
            text="Simulasi Pemantauan Beban Soket Prostesis",
            font=("Arial", 11),
            bg="#F1F5F9",
            fg="#64748B"
        ).pack()

        self.canvas = tk.Canvas(
            root,
            width=520,
            height=350,
            bg="white",
            highlightthickness=0
        )
        self.canvas.pack(pady=20)

        self.canvas.create_oval(
            125, 40, 395, 310,
            fill="#CBD5E1",
            outline="#64748B",
            width=7
        )

        self.canvas.create_oval(
            180, 95, 340, 255,
            fill="#DDB18D",
            outline="#A97D5B",
            width=2
        )

        self.canvas.create_text(
            260, 175,
            text="Model\nSisa Kaki",
            font=("Arial", 13, "bold"),
            fill="#684834"
        )

        self.positions = [
            ("DEPAN", 260, 75),
            ("BELAKANG", 260, 275),
            ("KIRI", 160, 175),
            ("KANAN", 360, 175)
        ]

        self.sensors = []
        self.values = []

        for name, x, y in self.positions:

            sensor = self.canvas.create_oval(
                x - 24, y - 24,
                x + 24, y + 24,
                fill="#94A3B8",
                outline=""
            )

            value = self.canvas.create_text(
                x, y,
                text="--",
                font=("Arial", 12, "bold"),
                fill="white"
            )

            self.sensors.append(sensor)
            self.values.append(value)

        self.canvas.create_text(
            260, 15, text="DEPAN",
            font=("Arial", 11, "bold")
        )

        self.canvas.create_text(
            260, 335, text="BELAKANG",
            font=("Arial", 11, "bold")
        )

        self.canvas.create_text(
            70, 175, text="KIRI",
            font=("Arial", 11, "bold")
        )

        self.canvas.create_text(
            450, 175, text="KANAN",
            font=("Arial", 11, "bold")
        )

        self.status = tk.Label(
            root,
            text="MENUNGGU DATA PUBLISHER",
            font=("Arial", 13, "bold"),
            bg="#64748B",
            fg="white",
            width=44,
            pady=10
        )
        self.status.pack()

        self.info = tk.Label(
            root,
            text="Belum ada data",
            font=("Arial", 11),
            bg="#F1F5F9"
        )
        self.info.pack(pady=10)

        tk.Label(
            root,
            text="Nilai relatif simulasi (0-100), bukan tekanan klinis",
            font=("Arial", 9),
            fg="#64748B",
            bg="#F1F5F9"
        ).pack()

    def listener_callback(self, msg):

        if len(msg.data) != 4:
            return

        self.last_received = time.monotonic()
        pressures = list(msg.data)

        for i, value in enumerate(pressures):

            if value > 60:
                color = "#DC2626"
            elif value > 40:
                color = "#F59E0B"
            else:
                color = "#16A34A"

            self.canvas.itemconfig(
                self.sensors[i],
                fill=color
            )

            self.canvas.itemconfig(
                self.values[i],
                text=f"{value:.0f}"
            )

        maximum = max(pressures)
        max_index = pressures.index(maximum)

        if maximum > 60:

            self.status.config(
                text="PERINGATAN: BEBAN TINGGI",
                bg="#DC2626"
            )

        elif maximum > 40:

            self.status.config(
                text="PERHATIAN: BEBAN MENINGKAT",
                bg="#D97706"
            )

        else:

            self.status.config(
                text="STATUS SIMULASI: NORMAL",
                bg="#16A34A"
            )

        self.info.config(
            text=f"Beban tertinggi: "
                 f"{self.positions[max_index][0]} "
                 f"({maximum:.0f}/100)"
        )

    def check_connection(self):

        if self.last_received is not None:
            if time.monotonic() - self.last_received > 2:

                self.status.config(
                    text="KONEKSI PUBLISHER TERPUTUS",
                    bg="#64748B"
                )

                self.info.config(
                    text="Data terakhir tidak lagi diperbarui"
                )

                for sensor, value in zip(
                    self.sensors, self.values
                ):
                    self.canvas.itemconfig(
                        sensor, fill="#94A3B8"
                    )
                    self.canvas.itemconfig(
                        value, text="--"
                    )


def main(args=None):

    rclpy.init(args=args)

    root = tk.Tk()
    node = PressureSubscriber(root)

    def update_ros():
        if rclpy.ok():
            rclpy.spin_once(node, timeout_sec=0.0)
            node.check_connection()
            root.after(50, update_ros)
        else:
            root.destroy()

    root.after(50, update_ros)

    try:
        root.mainloop()

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()