# SPDX-License-Identifier: MIT
def run(inputs, context):
    celsius = inputs['celsius']
    return {"fahrenheit": round(celsius * 9 / 5 + 32, 2), "kelvin": round(celsius + 273.15, 2)}
