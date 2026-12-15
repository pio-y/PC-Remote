from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.switch import Switch
import requests

Local_IP = "192.168.31.177"
TS_IP = "100.102.9.55"
SToken = "PC228PC"

class RemoteControllApp(App):
    def build(self):
        self.title = "Управление ПК"

        layout = BoxLayout(orientation='vertical', padding=40, spacing=30)

        self.use_remote = False
        
        switch_layout = BoxLayout(orientation='horizontal', size_hint=(1, 0.15), spacing=10)        
        layout.add_widget(Label(text="Управление ПК", font_size='24sp', size_hint=(1, 0.2)))

        self.status_label = Label(text = "Local", font_size = '16sp')

        self.network_switch = Switch(active=False)
        self.network_switch.bind(active=self.on_switch_toggle)

        switch_layout.add_widget(self.status_label)
        switch_layout.add_widget(self.network_switch)
        layout.add_widget(switch_layout)

        btn_monitor = Button(
            text = "Выключить Мониторы",
            font_size='20sp',
             background_color=(0.1, 0.5, 0.8, 1),
             size_hint=(1, 0.35)
        )
        btn_monitor.bind(on_press=self.offmonitor)
        layout.add_widget(btn_monitor)


        btn_shutdown = Button(
                    text = "Выключить Пк",
                    font_size='20sp',
                     background_color=(0.8, 0.2, 0.2, 1),
                     size_hint=(1, 0.35)
                )
        btn_shutdown.bind(on_press=self.shutdown)
        layout.add_widget(btn_shutdown)


        return layout

    def on_switch_toggle(self, instance, value):
            if value:
                self.use_remote = True
                self.status_label.text = "Tailscale"
            else:
                self.use_remote = False
                self.status_label.text = "Wi-Fi"
    
    def send_request(self, endpoint):
        current_ip = TS_IP if self.use_remote else Local_IP
        url = f"http://{current_ip}:5000/{endpoint}?token={SToken}"
        try:
            response = requests.get(url, timeout=3)
            return response.status_code == 200
        except Exception as e:
            print(f"Ошибка cети:{e}")
            return False

    def offmonitor(self, instance):
        self.send_request("offmonitor")


    def shutdown(self, instance):
        self.send_request("shutdown")


if __name__ == '__main__':
    RemoteControllApp().run()
