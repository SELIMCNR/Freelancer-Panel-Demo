def apply_theme(widget, theme="Fluent"):
    if theme == "Fluent":
        widget.setStyleSheet(open("assets/themes/fluent.qss").read())
    elif theme == "Dark":
        widget.setStyleSheet(open("assets/themes/dark.qss").read())
    else:
        widget.setStyleSheet(open("assets/themes/light.qss").read())