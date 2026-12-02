import math
from dataclasses import field

import flet as ft


@ft.control
class CalcButton(ft.Button):
    expand: int = field(default_factory=lambda: 1)


@ft.control
class DigitButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.WHITE_24
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.ORANGE
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ExtraActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.BLUE_GREY_100
    color: ft.Colors = ft.Colors.BLACK


@ft.control
class ScientificButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.WHITE_12
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class CalculatorApp(ft.Container):
    def init(self):
        self.reset()
        self.width = 480
        self.bgcolor = ft.Colors.BLACK
        self.border_radius = ft.BorderRadius.all(20)
        self.padding = 20
        self.result = ft.Text(value="0", color=ft.Colors.WHITE, size=24)

        # 科学計算モードのON/OFFスイッチ
        self.sci_switch = ft.Switch(
            value=True,
            active_color=ft.Colors.ORANGE,
            on_change=self.toggle_sci_mode,
        )

        # 追加した5つの科学計算ボタンの行
        self.sci_row = ft.Row(
            visible=True,
            controls=[
                ScientificButton(content="sin", on_click=self.button_clicked),
                ScientificButton(content="cos", on_click=self.button_clicked),
                ScientificButton(content="tan", on_click=self.button_clicked),
                ScientificButton(content="log", on_click=self.button_clicked),
                ScientificButton(content="√", on_click=self.button_clicked),
            ],
        )

        self.content = ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Row(
                            controls=[
                                self.sci_switch,
                                ft.Text("科学計算", color=ft.Colors.WHITE, size=12),
                            ]
                        ),
                        self.result,
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                self.sci_row,
                ft.Row(
                    controls=[
                        ExtraActionButton(content="AC", on_click=self.button_clicked),
                        ExtraActionButton(content="+/-", on_click=self.button_clicked),
                        ExtraActionButton(content="%", on_click=self.button_clicked),
                        ActionButton(content="/", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(content="7", on_click=self.button_clicked),
                        DigitButton(content="8", on_click=self.button_clicked),
                        DigitButton(content="9", on_click=self.button_clicked),
                        ActionButton(content="*", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(content="4", on_click=self.button_clicked),
                        DigitButton(content="5", on_click=self.button_clicked),
                        DigitButton(content="6", on_click=self.button_clicked),
                        ActionButton(content="-", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(content="1", on_click=self.button_clicked),
                        DigitButton(content="2", on_click=self.button_clicked),
                        DigitButton(content="3", on_click=self.button_clicked),
                        ActionButton(content="+", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(
                            content="0", expand=2, on_click=self.button_clicked
                        ),
                        DigitButton(content=".", on_click=self.button_clicked),
                        ActionButton(content="=", on_click=self.button_clicked),
                    ]
                ),
            ]
        )

    def toggle_sci_mode(self, e):
        self.sci_row.visible = self.sci_switch.value
        self.update()

    def button_clicked(self, e):
        data = e.control.content
        val = float(self.result.value) if self.result.value != "Error" else 0

        if self.result.value == "Error" or data == "AC":
            self.result.value = "0"
            self.reset()

        elif data in ("1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "."):
            if self.result.value == "0" or self.new_operand:
                self.result.value = data
                self.new_operand = False
            else:
                self.result.value = self.result.value + data

        elif data in ("+", "-", "*", "/"):
            self.result.value = self.calculate(
                self.operand1, float(self.result.value), self.operator
            )
            self.operator = data
            self.operand1 = (
                "0" if self.result.value == "Error" else float(self.result.value)
            )
            self.new_operand = True

        elif data == "=":
            self.result.value = self.calculate(
                self.operand1, float(self.result.value), self.operator
            )
            self.reset()

        elif data == "%":
            self.result.value = self.format_number(val / 100)
            self.reset()

        elif data == "+/-":
            if val > 0:
                self.result.value = "-" + str(self.result.value)
            elif val < 0:
                self.result.value = str(self.format_number(abs(val)))

        # 科学計算（5つのボタン）
        elif data == "sin":
            self.result.value = self.format_number(round(math.sin(math.radians(val)), 8))
            self.new_operand = True

        elif data == "cos":
            self.result.value = self.format_number(round(math.cos(math.radians(val)), 8))
            self.new_operand = True

        elif data == "tan":
            self.result.value = self.format_number(round(math.tan(math.radians(val)), 8))
            self.new_operand = True

        elif data == "log":
            self.result.value = (
                "Error" if val <= 0 else self.format_number(round(math.log10(val), 8))
            )
            self.new_operand = True

        elif data == "√":
            self.result.value = (
                "Error" if val < 0 else self.format_number(round(math.sqrt(val), 8))
            )
            self.new_operand = True

        self.update()

    def format_number(self, num):
        return int(num) if num % 1 == 0 else num

    def calculate(self, operand1, operand2, operator):
        if operator == "+":
            return self.format_number(operand1 + operand2)
        elif operator == "-":
            return self.format_number(operand1 - operand2)
        elif operator == "*":
            return self.format_number(operand1 * operand2)
        elif operator == "/":
            return "Error" if operand2 == 0 else self.format_number(operand1 / operand2)

    def reset(self):
        self.operator = "+"
        self.operand1 = 0
        self.new_operand = True


def main(page: ft.Page):
    page.title = "Appleの電卓のパクリ"
    calc = CalculatorApp()
    page.add(calc)


if __name__ == "__main__":
    ft.run(main)
