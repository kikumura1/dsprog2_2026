import flet as ft
import requests

HOST = "www." + "jma.go.jp"
AREA_URL = f"https://{HOST}/bosai/common/const/area.json"
FORECAST_BASE_URL = f"https://{HOST}/bosai/forecast/data/forecast/{{}}.json"


def main(page: ft.Page):
    page.title = "気象庁 天気予報アプリ"
    page.window.width = 500
    page.window.height = 600
    page.padding = 20

    # 地域リスト（都道府県レベル: offices）をJSONで取得
    res = requests.get(AREA_URL)
    area_data = res.json()
    offices = area_data["offices"]

    dropdown_options = [
        ft.dropdown.Option(key=code, text=info["name"])
        for code, info in offices.items()
    ]

    result_text = ft.Text(value="地域を選択してください", size=16)

    def on_region_change(e):
        region_code = region_dropdown.value
        if not region_code:
            return

        url = FORECAST_BASE_URL.format(region_code)
        forecast_res = requests.get(url)

        if forecast_res.status_code == 200:
            data = forecast_res.json()
            publishing_office = data[0]["publishingOffice"]
            report_datetime = data[0]["reportDatetime"]
            time_series = data[0]["timeSeries"][0]

            area_name = time_series["areas"][0]["area"]["name"]
            weathers = time_series["areas"][0]["weathers"]
            times = time_series["timeDefines"]

            lines = [
                f"発表機関: {publishing_office}",
                f"発表日時: {report_datetime}",
                f"対象エリア: {area_name}",
                "--------------------",
            ]
            for t, w in zip(times, weathers):
                lines.append(f"・{t[:10]} : {w}")

            result_text.value = "\n".join(lines)
        else:
            result_text.value = "天気情報の取得に失敗しました。"

        page.update()

    region_dropdown = ft.Dropdown(
        label="地域を選択",
        options=dropdown_options,
        on_select=on_region_change,
        width=300,
    )

    page.add(
        ft.Text("天気予報アプリ", size=24, weight=ft.FontWeight.BOLD),
        region_dropdown,
        ft.Divider(),
        result_text,
    )


ft.run(main)
