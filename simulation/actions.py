def generate_actions(flood, heat, air):
    actions = []

    if flood > 60:
        actions.append("🌧 Improve stormwater drainage and retention basins")

    if heat > 60:
        actions.append("🌳 Increase urban green canopy and reflective surfaces")

    if air > 60:
        actions.append("🚦 Implement traffic control and emission zones")

    if flood < 40 and heat < 40 and air < 40:
        actions.append("✅ Urban system operating in resilient state")

    return actions