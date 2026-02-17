import flet as ft
import requests

def main(page: ft.Page):
    page.title = "Dubai Weather"

    result = ft.Text()

    def get_weather(e):
        url = "https://api.open-meteo.com/v1/forecast?latitude=25.276987&longitude=55.296249&hourly=temperature_2m&forecast_days=1"
        r = requests.get(url)

        if r.status_code == 200:
            data = r.json()
            times = data["hourly"]["time"]
            temps = data["hourly"]["temperature_2m"]

            avg = sum(temps)/len(temps)
            max_t = max(temps)
            min_t = min(temps)

            max_time = times[temps.index(max_t)]
            min_time = times[temps.index(min_t)]

            temps_f = [(t*9/5)+32 for t in temps]
            avg_f = sum(temps_f)/len(temps_f)

            result.value = (
                f"Dubai Weather Report\n\n"
                f"Average: {avg:.2f}°C ({avg_f:.2f}°F)\n"
                f"Highest: {max_t}°C at {max_time}\n"
                f"Lowest: {min_t}°C at {min_time}\n"
                f"Range: {max_t-min_t:.2f}°C"
            )
        else:
            result.value = "Error"

        page.update()

    page.add(
        ft.ElevatedButton("Get Weather", on_click=get_weather),
        result
    )

ft.app(target=main)
